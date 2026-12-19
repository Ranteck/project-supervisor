"""Pruebas de la configuración aprobada, aisladas del home de Denis."""
import contextlib
import io
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import configurar

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "configurar.py"
SECRET = "CENTINELA_secreto_que_no_debe_salir"
CODEX = "codex@openai-codex"
MEM = "claude-mem@thedotmack"
PROJECTS = (
    "Proyectos/trading-engine_v3", "Proyectos/project-supervisor",
    "Documentos/ai_hunting", "Documentos/Flock/Dani OS/flock-validate",
    "Proyectos/website-personal", "Proyectos/backoffice-flock",
    "Proyectos/hex-notion", ".", ".orca/bots/supervisor",
    "Documentos/Flock/Dani OS/flock-agents-os", "Proyectos/Rastro-dev",
    "Documentos/Hunting de ai", "Proyectos/strong-mode",
    "Proyectos/strong-mode-tsconfig", "Proyectos/Linux/umbriel-dotfiles-desktop",
    "Proyectos/Linux/hyprland-config/agent-sync", "Proyectos/rebake",
    "Proyectos/whispy", "Proyectos/ldtray", "Proyectos/house-rules",
    "Proyectos/daily-flock", "Proyectos/skills/ai-native-sdlc",
    "Proyectos/repo-de-repos", "Documentos/Flock",
)

FAKE = r"""
import json, os, pathlib, sys
h = pathlib.Path(os.environ["HOME"])
profile = pathlib.Path(os.environ.get("CLAUDE_CONFIG_DIR", h / ".claude"))
config = h / ".claude.json" if profile == h / ".claude" else profile / ".claude.json"
def load(p):
    return json.loads(p.read_text()) if p.exists() else {}
def save(p, d):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d))
args = sys.argv[1:]
scope = args[args.index("--scope") + 1]
cwd = str(pathlib.Path.cwd())
if args[0] == "mcp":
    d = load(config)
    servers = d.setdefault("mcpServers", {}) if scope == "user" else d.setdefault("projects", {}).setdefault(cwd, {}).setdefault("mcpServers", {})
    name = args[2]
    if args[1] == "add-json":
        assert args[3] == "-"
        value = json.load(sys.stdin)
        if os.environ.get("FAIL_MCP") == name:
            print(value, file=sys.stderr)
            sys.exit(1)
        assert name not in servers
        servers[name] = value
    else:
        del servers[name]
    save(config, d)
    if os.environ.get("CUT_MCP") == name:
        os.kill(os.getppid(), 9)
elif args[0] == "plugin":
    path = profile / "plugins/installed_plugins.json"
    d = load(path)
    items = d.setdefault("plugins", {}).setdefault(args[2], [])
    entry = {"scope": scope}
    if scope != "user":
        entry["projectPath"] = cwd
    settings = profile / "settings.json" if scope == "user" else pathlib.Path(cwd) / ".claude" / ("settings.json" if scope == "project" else "settings.local.json")
    s = load(settings)
    enabled = s.setdefault("enabledPlugins", {})
    if args[1] == "uninstall":
        assert "--keep-data" in args
        items.remove(entry)
        enabled.pop(args[2], None)
    else:
        items.append(entry)
        enabled[args[2]] = True
    save(path, d)
    save(settings, s)
else:
    sys.exit(1)
"""


class ConfigurarTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name)
        self.env = dict(os.environ, HOME=str(self.home))
        self.env.pop("CLAUDE_CONFIG_DIR", None)
        self.env.pop("CLAUDECODE", None)
        bin_dir = self.home / "bin"
        bin_dir.mkdir()
        claude = bin_dir / "claude"
        claude.write_text("#!" + sys.executable + "\n" + FAKE)
        claude.chmod(0o700)
        self.env["PATH"] = str(bin_dir) + os.pathsep + self.env["PATH"]
        for project in PROJECTS:
            (self.home / project / ".claude").mkdir(parents=True, exist_ok=True)
        self.settings = self.home / ".claude/settings.json"
        self.personal = self.home / ".claude-personal/settings.json"
        self.global_config = self.home / ".claude.json"
        self.personal_config = self.home / ".claude-personal/.claude.json"
        self.state = self.home / ".local/state/supervisar/menos-tokens"
        self.write(self.settings, {"enabledPlugins": {"property-based-testing@trailofbits": True}, "other": SECRET})
        self.write(self.personal, {"enabledPlugins": {MEM: True}})
        for f in (self.global_config, self.personal_config):
            self.write(f, {"mcpServers": {
                "railway": {"command": SECRET},
                "id-brain": {"command": SECRET},
                "taskflowhub": {"command": SECRET},
                "serena": {"command": "true"},
            }, "projects": {}})
        d = self.read(self.personal_config)
        d["mcpServers"]["hex"] = {"command": SECRET}
        self.write(self.personal_config, d)

    def read(self, path):
        return json.loads(path.read_text())

    def write(self, path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value))
        path.chmod(0o640)

    def run_cli(self, *args, ok=True, extra=None, script=SCRIPT):
        result = subprocess.run(
            [sys.executable, str(script), *args, "--home", str(self.home)],
            env={**self.env, **(extra or {})}, text=True, capture_output=True,
        )
        self.assertNotIn(SECRET, result.stdout + result.stderr)
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return result

    def code(self):
        result = self.run_cli("ver")
        match = re.search(r"Código: ([a-f0-9]+)", result.stdout)
        self.assertIsNotNone(match)
        return match[1]

    def apply(self):
        code = self.code()
        self.run_cli("aplicar", code)
        return code

    def test_sin_aprobar_no_cambia_nada(self):
        before = self.settings.read_bytes()
        self.run_cli("aplicar", "incorrecto", ok=False)
        code = self.code()
        d = self.read(self.settings)
        d["enabledPlugins"]["property-based-testing@trailofbits"] = False
        self.write(self.settings, d)
        changed = self.settings.read_bytes()
        self.run_cli("aplicar", code, ok=False)
        self.assertTrue(self.settings.read_bytes() == changed)
        self.assertFalse(self.state.exists())
        # La lista sin aceptar tampoco habilita un código correcto.
        copy = self.home / "configurar.py"
        copy.write_bytes(SCRIPT.read_bytes())
        (self.home / "lista.md").write_text("Estado: borrador\n")
        self.run_cli("aplicar", self.code(), ok=False, script=copy)
        self.assertTrue(self.settings.read_bytes() == changed)
        self.assertNotEqual(before, changed)

    def test_aplicar_y_deshacer_deja_igual(self):
        files = (self.settings, self.personal, self.global_config, self.personal_config)
        before = [self.read(f) for f in files]
        self.apply()
        self.assertNotIn("railway", self.read(self.global_config)["mcpServers"])
        project = str(self.home / "Documentos/ai_hunting")
        self.assertIn("railway", self.read(self.global_config)["projects"][project]["mcpServers"])
        self.run_cli("deshacer")
        for f, old in zip(files, before):
            actual = self.read(f)
            if "projects" in old:
                # Claude conserva metadatos de proyectos recién registrados.
                self.assertTrue(actual["mcpServers"] == old["mcpServers"])
                self.assertFalse(any(p.get("mcpServers") for p in actual["projects"].values()))
            else:
                self.assertTrue(actual == old)
        self.assertFalse((self.home / "Documentos/ai_hunting/.claude/settings.local.json").exists())

    def test_deshacer_respeta_cambios_posteriores(self):
        self.apply()
        d = self.read(self.settings)
        d["enabledPlugins"]["property-based-testing@trailofbits"] = True
        d["other"] = "nuevo"
        self.write(self.settings, d)
        g = self.read(self.global_config)
        p = str(self.home / "Documentos/ai_hunting")
        g["projects"][p]["mcpServers"]["railway"] = {"command": "nuevo"}
        self.write(self.global_config, g)
        result = self.run_cli("deshacer")
        self.assertIn("railway", result.stdout + result.stderr)
        self.assertIn("property-based-testing@trailofbits", result.stdout + result.stderr)
        self.assertEqual(self.read(self.settings)["other"], "nuevo")
        self.assertEqual(self.read(self.global_config)["projects"][p]["mcpServers"]["railway"]["command"], "nuevo")

    def test_conserva_otras_claves_y_permisos(self):
        self.apply()
        self.assertEqual(stat.S_IMODE(self.settings.stat().st_mode), 0o640)
        self.assertTrue(self.read(self.settings)["other"] == SECRET)
        self.assertEqual(stat.S_IMODE(self.state.stat().st_mode), 0o700)
        for p in self.state.iterdir():
            self.assertEqual(stat.S_IMODE(p.stat().st_mode), 0o600)

    def test_si_falla_agregar_no_borra_el_global(self):
        self.run_cli("aplicar", self.code(), ok=False, extra={"FAIL_MCP": "taskflowhub"})
        for f in (self.global_config, self.personal_config):
            self.assertIn("taskflowhub", self.read(f)["mcpServers"])
            self.assertIn("railway", self.read(f)["mcpServers"])
        self.run_cli("deshacer")

    def test_no_imprime_valores(self):
        self.run_cli("ver")
        self.run_cli("aplicar", self.code(), ok=False, extra={"FAIL_MCP": "railway"})

    def test_corte_a_mitad_se_retoma_y_se_deshace(self):
        code = self.code()
        self.run_cli("aplicar", code, ok=False, extra={"CUT_MCP": "railway"})
        self.run_cli("aplicar", code)
        self.run_cli("deshacer")
        self.assertIn("railway", self.read(self.global_config)["mcpServers"])

    def test_codex_en_dos_ambitos(self):
        for profile in (self.settings.parent, self.personal.parent):
            f = profile / "plugins/installed_plugins.json"
            entries = [{"scope": "user"}, {"scope": "project", "projectPath": str(self.home / "Proyectos/project-supervisor")}]
            self.write(f, {"plugins": {CODEX: entries}})
            s = self.read(profile / "settings.json")
            s["enabledPlugins"][CODEX] = True
            self.write(profile / "settings.json", s)
        project_settings = self.home / "Proyectos/project-supervisor/.claude/settings.json"
        self.write(project_settings, {"enabledPlugins": {CODEX: False}})
        self.apply()
        for profile in (self.settings.parent, self.personal.parent):
            self.assertFalse(self.read(profile / "plugins/installed_plugins.json")["plugins"][CODEX])
        self.run_cli("deshacer")
        for profile in (self.settings.parent, self.personal.parent):
            self.assertEqual(len(self.read(profile / "plugins/installed_plugins.json")["plugins"][CODEX]), 2)
            self.assertTrue(self.read(profile / "settings.json")["enabledPlugins"][CODEX])
        self.assertIs(self.read(project_settings)["enabledPlugins"][CODEX], False)

    def codex_profiles(self, shared=True):
        installed = self.settings.parent / "plugins/installed_plugins.json"
        personal_installed = self.personal.parent / "plugins/installed_plugins.json"
        entries = [{"scope": "user"}, {"scope": "project", "projectPath": str(self.home)}]
        self.write(installed, {"plugins": {CODEX: entries}})
        if shared:
            personal_installed.parent.symlink_to(installed.parent, target_is_directory=True)
        else:
            self.write(personal_installed, self.read(installed))
        for path in (self.settings, self.personal):
            data = self.read(path)
            data["enabledPlugins"][CODEX] = False
            self.write(path, data)
        paths = (self.settings, self.personal, installed, personal_installed)
        return {path: self.read(path) for path in paths}

    def cut_after_first_profile(self, code):
        change = configurar.plan(self.home)
        boundary = len(change["operations"]) - 2
        write = configurar.write

        def cut(path, data, *args, **kwargs):
            write(path, data, *args, **kwargs)
            if path == self.state / "copia.json" and data.get("completed") == boundary:
                raise PermissionError(13, "interrupted")

        with patch.object(configurar, "write", side_effect=cut):
            self.assertEqual(self.cli_stderr("aplicar", code)[0], 1)
        state = self.read(self.state / "copia.json")
        self.assertEqual((state["started"], state["completed"]), (boundary, boundary))
        self.assertEqual(state["change"], change)
        self.assertNotIn(CODEX, self.read(self.settings)["enabledPlugins"])
        self.assertIs(self.read(self.personal)["enabledPlugins"][CODEX], False)

    def assert_shared_codex_undone(self, before):
        result = self.run_cli("deshacer")
        self.assertNotIn("Cambió después", result.stdout + result.stderr)
        for path, expected in before.items():
            actual = self.read(path)
            if path.name == "installed_plugins.json":
                self.assertCountEqual(actual["plugins"][CODEX], expected["plugins"][CODEX])
            else:
                self.assertEqual(actual, expected)
        self.assertTrue(self.personal.parent.joinpath("plugins").is_symlink())

    def assert_shared_codex_applied(self):
        for path in (self.settings, self.personal):
            self.assertNotIn(CODEX, self.read(path)["enabledPlugins"])
        self.assertFalse(self.read(self.settings.parent / "plugins/installed_plugins.json")["plugins"][CODEX])
        journal = self.read(self.state / "copia.json")
        self.assertEqual(journal["completed"], len(journal["change"]["operations"]))

    def test_codex_plugins_compartidos_aplicar_y_deshacer(self):
        before = self.codex_profiles()
        self.apply()
        self.assert_shared_codex_applied()
        self.assert_shared_codex_undone(before)

    def test_codex_plugins_compartidos_retomar_y_deshacer(self):
        before = self.codex_profiles()
        code = self.code()
        self.cut_after_first_profile(code)
        self.run_cli("aplicar", code)
        self.assert_shared_codex_applied()
        self.assert_shared_codex_undone(before)

    def test_codex_plugins_compartidos_deshacer_a_medias(self):
        before = self.codex_profiles()
        self.cut_after_first_profile(self.code())
        self.assert_shared_codex_undone(before)

    def test_codex_sin_enlace_desaparecido_por_fuera_frena(self):
        self.codex_profiles(shared=False)
        code = self.code()
        self.cut_after_first_profile(code)
        installed = self.personal.parent / "plugins/installed_plugins.json"
        self.write(installed, {"plugins": {CODEX: []}})
        result = self.run_cli("aplicar", code, ok=False)
        self.assertIn("Cambió desde la aprobación", result.stderr)
        self.assertIs(self.read(self.personal)["enabledPlugins"][CODEX], False)

    def remove_personal_codex_setting(self):
        data = self.read(self.personal)
        del data["enabledPlugins"][CODEX]
        self.write(self.personal, data)

    def test_codex_compartido_retomar_sin_clave_personal(self):
        before = self.codex_profiles()
        code = self.code()
        self.cut_after_first_profile(code)
        self.remove_personal_codex_setting()
        self.run_cli("aplicar", code)
        self.assert_shared_codex_applied()
        self.assert_shared_codex_undone(before)

    def test_codex_compartido_deshacer_sin_clave_personal(self):
        before = self.codex_profiles()
        self.cut_after_first_profile(self.code())
        self.remove_personal_codex_setting()
        self.assert_shared_codex_undone(before)

    def test_codex_sin_enlace_clave_personal_ausente_frena(self):
        self.codex_profiles(shared=False)
        code = self.code()
        self.cut_after_first_profile(code)
        self.remove_personal_codex_setting()
        result = self.run_cli("aplicar", code, ok=False)
        self.assertIn("Cambió desde la aprobación", result.stderr)
        self.assertNotIn(CODEX, self.read(self.personal)["enabledPlugins"])

    def test_codex_compartido_clave_personal_distinta_frena(self):
        self.codex_profiles()
        code = self.code()
        self.cut_after_first_profile(code)
        data = self.read(self.personal)
        data["enabledPlugins"][CODEX] = True
        self.write(self.personal, data)
        result = self.run_cli("aplicar", code, ok=False)
        self.assertIn("Cambió desde la aprobación", result.stderr)
        self.assertIs(self.read(self.personal)["enabledPlugins"][CODEX], True)

    def test_claude_mem_en_los_dos_perfiles(self):
        memory = self.home / ".claude-mem/settings.json"
        self.write(memory, {"CLAUDE_MEM_CLAUDE_CONFIG_DIR": SECRET})
        before = memory.read_bytes()
        self.apply()
        for f in (self.settings, self.personal):
            self.assertTrue(self.read(f)["enabledPlugins"][MEM])
        self.assertTrue(memory.read_bytes() == before)

    def test_lenguajes_por_proyecto(self):
        self.apply()
        def enabled(project, plugin):
            return self.read(self.home / project / ".claude/settings.local.json")["enabledPlugins"][plugin + "@claude-plugins-official"]
        self.assertTrue(enabled("Proyectos/project-supervisor", "typescript-lsp"))
        self.assertTrue(enabled("Proyectos/project-supervisor", "pyright-lsp"))
        self.assertTrue(enabled("Proyectos/rebake", "rust-analyzer-lsp"))
        self.assertFalse(self.read(self.settings)["enabledPlugins"]["typescript-lsp@claude-plugins-official"])

    def test_la_tabla_coincide_con_la_lista(self):
        sys.path.insert(0, str(HERE))
        import configurar
        lista = (HERE / "lista.md").read_text()
        self.assertEqual(set(configurar.PROJECTS), set(PROJECTS))
        base = lista.split("**Plugins (8):**", 1)[1].split("**MCP propios:**", 1)[0]
        base_names = set(re.findall(r"`([^@`]+)`", base)) - {"~/.claude"}
        self.assertEqual({key.split("@")[0] for key in configurar.BASE_PLUGINS}, base_names)
        off = lista.split("## Se apagan en general", 1)[1].split("## Lo que suma cada proyecto", 1)[0]
        off_names = {key.split("@")[0].replace("-output-style", "") for key in configurar.OFF_PLUGINS}
        self.assertEqual(len(off_names), 32)
        for name in off_names:
            self.assertRegex(off, r"(?<![\w-])" + re.escape(name) + r"(?![\w-])")
        rows = lista.split("## Lo que suma cada proyecto", 1)[1].split("### Servidores", 1)[0]
        for row in rows.splitlines():
            if not row.startswith("|") or row.startswith(("| Carpeta", "| ---")):
                continue
            project, plugins, mcp, _ = [part.strip() for part in row.strip("|").split("|")]
            path = next(p for p in PROJECTS if p == project or p == "Proyectos/" + project
                        or (project == "~ (home)" and p == ".") or (project == "~/.orca/bots/supervisor" and p == ".orca/bots/supervisor"))
            plugin_names = {key.split("@")[0] for key in configurar.PROJECTS[path]}
            expected_plugins = {name.strip() for name in plugins.split(",") if name.strip() and "(ya está" not in name}
            self.assertEqual(plugin_names, expected_plugins)
            mcp_names = {name for name, projects in configurar.PROJECT_MCP.items() if path in projects}
            expected_mcp = {name.strip() for name in mcp.split(",") if name.strip() and "(ya está" not in name and name.strip() != "bybit"}
            self.assertEqual(mcp_names, expected_mcp)
        languages = lista.split("### Servidores de lenguaje", 1)[1].split("## Conectores", 1)[0]
        for language, paths in configurar.LANGUAGES.items():
            row = next(line for line in languages.splitlines() if line.startswith(f"| {language} |"))
            names = row.strip("|").split("|")[1].strip()
            expected = set(re.findall(r"(?:^|, )([^,(]+?) \(", names))
            actual = {p.removeprefix("Proyectos/") if p.startswith("Proyectos/Linux/") else
                      p if p == "Documentos/Hunting de ai" else Path(p).name for p in paths}
            self.assertEqual(actual, expected)
        connectors = lista.split("## Conectores que se apagan", 1)[1].split("## Para tener en cuenta", 1)[0]
        for name in configurar.CONNECTORS:
            self.assertIn(name, " ".join(connectors.split()))

    def test_local_existente_no_se_pisa(self):
        project = str(self.home / "Documentos/ai_hunting")
        d = self.read(self.global_config)
        d["projects"][project] = {"mcpServers": {"railway": {"command": "local"}}}
        self.write(self.global_config, d)
        self.apply()
        self.assertEqual(self.read(self.global_config)["projects"][project]["mcpServers"]["railway"]["command"], "local")
        self.run_cli("deshacer")
        self.assertEqual(self.read(self.global_config)["projects"][project]["mcpServers"]["railway"]["command"], "local")

    def test_no_reaplica_una_entrada_que_cambio_despues(self):
        code = self.apply()
        d = self.read(self.settings)
        d["enabledPlugins"]["property-based-testing@trailofbits"] = True
        self.write(self.settings, d)
        self.run_cli("aplicar", code, ok=False)
        self.assertTrue(self.read(self.settings)["enabledPlugins"]["property-based-testing@trailofbits"])

    def test_deshacer_no_toca_operaciones_que_no_empezaron(self):
        # Un alta falla antes de que se quite ningún MCP global ni codex.
        installed = self.settings.parent / "plugins/installed_plugins.json"
        self.write(installed, {"plugins": {CODEX: [{"scope": "user"}]}})
        d = self.read(self.settings)
        d["enabledPlugins"][CODEX] = True
        self.write(self.settings, d)
        self.run_cli("aplicar", self.code(), ok=False, extra={"FAIL_MCP": "railway"})
        # Otro proceso quitó codex mientras la operación estaba interrumpida.
        self.write(installed, {"plugins": {CODEX: []}})
        d = self.read(self.settings)
        d["enabledPlugins"].pop(CODEX)
        self.write(self.settings, d)
        self.run_cli("deshacer")
        self.assertFalse(self.read(installed)["plugins"][CODEX])
        self.assertNotIn(CODEX, self.read(self.settings)["enabledPlugins"])

    def test_retomar_no_sobrescribe_el_estado_de_codex(self):
        installed = self.settings.parent / "plugins/installed_plugins.json"
        self.write(installed, {"plugins": {CODEX: [{"scope": "user"}]}})
        d = self.read(self.settings)
        d["enabledPlugins"][CODEX] = True
        self.write(self.settings, d)
        code = self.code()
        self.run_cli("aplicar", code, ok=False, extra={"FAIL_MCP": "railway"})
        d = self.read(self.settings)
        d["enabledPlugins"][CODEX] = False
        self.write(self.settings, d)
        self.run_cli("aplicar", code, ok=False)
        self.assertIs(self.read(self.settings)["enabledPlugins"][CODEX], False)
        self.assertEqual(len(self.read(installed)["plugins"][CODEX]), 1)

    def test_aplicar_dos_veces_es_igual(self):
        code = self.apply()
        before = {f: f.read_bytes() for f in (self.settings, self.personal, self.global_config, self.personal_config)}
        self.run_cli("aplicar", code)
        self.assertTrue(all(f.read_bytes() == content for f, content in before.items()))
        self.run_cli("deshacer")
        self.assertIn("railway", self.read(self.global_config)["mcpServers"])


    def cli(self, *args):
        with patch.object(sys, "argv", ["configurar.py", *args, "--home", str(self.home)]):
            with patch.dict("os.environ", self.env, clear=True):
                return configurar.main()

    def test_escritura_concurrente_en_settings(self):
        code = self.code()
        write = configurar.write
        injected = False

        def concurrent_write(path, data, mode=None, **kwargs):
            nonlocal injected
            if path == self.settings and not injected:
                injected = True
                latest = self.read(path)
                latest["anotherSession"] = "guardado"
                self.write(path, latest)
            return write(path, data, mode, **kwargs)

        with patch.object(configurar, "write", side_effect=concurrent_write):
            self.assertEqual(self.cli("aplicar", code), 0)
        self.assertTrue(injected)
        self.assertEqual(self.read(self.settings).get("anotherSession"), "guardado")

    def test_deshacer_escritura_concurrente_en_settings(self):
        self.apply()
        write = configurar.write
        injected = False

        def concurrent_write(path, data, mode=None, **kwargs):
            nonlocal injected
            if path == self.settings and not injected:
                injected = True
                latest = self.read(path)
                latest["anotherSession"] = "guardado"
                self.write(path, latest)
            return write(path, data, mode, **kwargs)

        with patch.object(configurar, "write", side_effect=concurrent_write):
            self.assertEqual(self.cli("deshacer"), 0)
        self.assertTrue(injected)
        self.assertEqual(self.read(self.settings).get("anotherSession"), "guardado")

    def test_archivo_settings_simbolico(self):
        target = self.home / "shared-settings.json"
        self.settings.rename(target)
        self.settings.symlink_to(target)
        before = self.read(target)
        self.apply()
        self.assertTrue(self.settings.is_symlink())
        self.assertTrue(self.read(target)["enabledPlugins"][configurar.BASE_PLUGINS[0]])
        self.run_cli("deshacer")
        self.assertTrue(self.settings.is_symlink())
        self.assertTrue(self.read(target) == before)
        target.unlink()
        self.apply()
        self.run_cli("deshacer")
        self.assertTrue(self.settings.is_symlink())
        self.assertFalse(target.exists())

    def cut_codex_uninstall(self):
        installed = self.settings.parent / "plugins/installed_plugins.json"
        self.write(installed, {"plugins": {configurar.CODEX: [{"scope": "user"}]}})
        data = self.read(self.settings)
        data["enabledPlugins"][configurar.CODEX] = True
        self.write(self.settings, data)
        fake = self.home / "bin/claude"
        original = fake.read_text()
        fake.write_text(original.replace(
            "    save(path, d)\n    save(settings, s)",
            "    save(path, d)\n    os.kill(os.getppid(), 9)\n    sys.exit(0)\n    save(settings, s)",
        ))
        code = self.code()
        self.run_cli("aplicar", code, ok=False)
        self.assertFalse(self.read(installed)["plugins"][configurar.CODEX])
        self.assertTrue(self.read(self.settings)["enabledPlugins"][configurar.CODEX])
        fake.write_text(original)
        return code, installed

    def test_codex_corte_entre_registro_y_settings(self):
        code, _ = self.cut_codex_uninstall()
        self.run_cli("aplicar", code)
        self.assertNotIn(configurar.CODEX, self.read(self.settings)["enabledPlugins"])

    def test_deshacer_codex_corte_entre_registro_y_settings(self):
        _, installed = self.cut_codex_uninstall()
        self.run_cli("deshacer")
        self.assertEqual(self.read(installed)["plugins"][configurar.CODEX], [{"scope": "user"}])
        self.assertTrue(self.read(self.settings)["enabledPlugins"][configurar.CODEX])

    def test_reintentos_y_entrada_concurrente(self):
        key = configurar.BASE_PLUGINS[0]
        op = {"kind": "settings", "file": str(self.settings), "group": "enabledPlugins",
              "key": key, "before": [], "after": [True]}
        write = configurar.write
        attempts = 0

        def concurrent_write(path, data, mode=None, **kwargs):
            nonlocal attempts
            attempts += 1
            latest = self.read(path)
            latest["anotherSession"] = attempts
            self.write(path, latest)
            return write(path, data, mode, **kwargs)

        with patch.object(configurar, "write", side_effect=concurrent_write):
            with self.assertRaises(configurar.ConcurrentWrite):
                configurar.set_entry(op, op["after"], op["before"])
        self.assertEqual(attempts, 3)
        self.assertNotIn(key, self.read(self.settings)["enabledPlugins"])
        self.assertEqual(self.read(self.settings)["anotherSession"], 3)

        def change_own_entry(path, data, mode=None, **kwargs):
            latest = self.read(path)
            latest["enabledPlugins"][key] = False
            self.write(path, latest)
            return write(path, data, mode, **kwargs)

        with patch.object(configurar, "write", side_effect=change_own_entry):
            with self.assertRaises(configurar.ConfigError):
                configurar.set_entry(op, op["after"], op["before"])
        self.assertIs(self.read(self.settings)["enabledPlugins"][key], False)
        latest = self.read(self.settings)
        latest["enabledPlugins"][key] = True
        self.write(self.settings, latest)
        with patch.object(configurar, "write", side_effect=change_own_entry):
            self.assertFalse(configurar.set_entry(op, op["before"], op["after"], undo=True))
        self.assertIs(self.read(self.settings)["enabledPlugins"][key], False)

    def cli_stderr(self, *args):
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            code = self.cli(*args)
        self.assertNotIn(SECRET, stderr.getvalue())
        return code, stderr.getvalue()

    def failing_after(self, successes):
        change_entry = configurar.change_entry
        calls = 0

        def flaky(*args, **kwargs):
            nonlocal calls
            calls += 1
            if calls > successes:
                raise PermissionError(13, SECRET)
            return change_entry(*args, **kwargs)

        return patch.object(configurar, "change_entry", side_effect=flaky)

    def test_dentro_de_claude_code_aplicar_y_deshacer_se_niegan(self):
        code = self.code()
        result = self.run_cli("aplicar", code, ok=False, extra={"CLAUDECODE": "1"})
        self.assertIn("terminal fuera de Claude Code", result.stderr)
        self.assertFalse(self.state.exists())
        self.run_cli("ver", extra={"CLAUDECODE": "1"})
        self.run_cli("aplicar", code)
        before = {f: f.read_bytes() for f in (
            self.settings, self.personal, self.global_config, self.personal_config,
            self.state / "copia.json")}
        result = self.run_cli("deshacer", ok=False, extra={"CLAUDECODE": "1"})
        self.assertIn("terminal fuera de Claude Code", result.stderr)
        self.assertTrue(all(f.read_bytes() == content for f, content in before.items()))

    def test_error_inesperado_nombra_la_operacion_y_avisa_que_quedo_a_medias(self):
        code = self.code()
        with self.failing_after(2):
            status, stderr = self.cli_stderr("aplicar", code)
        self.assertEqual(status, 1)
        self.assertIn("PermissionError", stderr)
        self.assertIn("13", stderr)
        self.assertRegex(stderr, r"Falló .*(settings|\.claude)")
        self.assertIn("repetí aplicar con el mismo código o corré deshacer", stderr)
        self.assertRegex(self.run_cli("ver").stdout, r"Aplicadas: \d+ de \d+")
        self.run_cli("aplicar", code)
        self.assertRegex(self.run_cli("ver").stdout, r"Aplicadas: (\d+) de \1\b")
        with self.failing_after(2):
            status, stderr = self.cli_stderr("deshacer")
        self.assertEqual(status, 1)
        self.assertIn("PermissionError", stderr)
        self.assertIn("repetí deshacer", stderr)
        self.assertNotIn("aplicar", stderr)
        self.assertIn("Deshacer en curso", self.run_cli("ver").stdout)
        self.run_cli("deshacer")

    def test_error_antes_de_cambiar_algo_no_dice_a_medias(self):
        with patch.object(configurar, "current", side_effect=PermissionError(13, SECRET)):
            status, stderr = self.cli_stderr("aplicar", "abc")
        self.assertEqual(status, 1)
        self.assertNotIn("a medias", stderr)
        self.assertFalse(self.state.exists())

    def test_deniedmcpservers_ajenos_se_conservan(self):
        ajenos = [{"serverName": "ajeno"}, {"serverCommand": ["x"]}]
        for f in (self.settings, self.personal):
            d = self.read(f)
            d["deniedMcpServers"] = list(ajenos)
            self.write(f, d)
        before = [self.read(f) for f in (self.settings, self.personal)]
        self.apply()
        for f in (self.settings, self.personal):
            self.assertEqual(self.read(f)["deniedMcpServers"][:2], ajenos)
        self.run_cli("deshacer")
        self.assertEqual([self.read(f) for f in (self.settings, self.personal)], before)

    def test_nombres_bloqueados_exactos(self):
        lista = (HERE / "lista.md").read_text()
        total, producto, ingenieria = map(int, re.search(
            r"(\d+) servidores MCP \((\d+) y (\d+);", " ".join(lista.split())).groups())
        pm = ("slack", "linear", "asana", "monday", "clickup", "atlassian", "notion",
              "figma", "amplitude", "amplitude-eu", "pendo", "intercom", "fireflies",
              "google calendar", "gmail", "similarweb")
        eng = ("slack", "linear", "asana", "atlassian", "notion", "github", "pagerduty",
               "datadog", "google calendar", "gmail")
        self.assertEqual((len(pm), len(eng), total), (producto, ingenieria, 26))
        plugins = {f"plugin:product-management:{n}" for n in pm} | {f"plugin:engineering:{n}" for n in eng}
        conectores = ("Claude Docs", "github", "Microsoft 365", "Claude Academy", "Slack",
                      "LunarCrush", "Crypto.com", "Scholar Gateway", "Mermaid Chart",
                      "Google Drive", "Gmail", "Vercel")
        texto = " ".join(lista.split())
        lista_conectores = "Claude Docs, github" + texto.split("Claude Docs, github", 1)[1].split(" y, salvo")[0]
        self.assertEqual(set(lista_conectores.split(", ")), set(conectores))
        todos = {"claude.ai " + n for n in conectores + ("Google Calendar",)}
        self.apply()

        def names(path):
            return {e["serverName"] for e in self.read(path)["deniedMcpServers"]}

        self.assertEqual(names(self.settings), plugins)
        self.assertEqual(names(self.personal), plugins)
        local = ".claude/settings.local.json"
        self.assertEqual(names(self.home / "Proyectos/hex-notion" / local), todos - {"claude.ai Google Calendar"})
        self.assertEqual(names(self.home / "Proyectos/rebake" / local), todos)
        self.assertEqual(names(self.home / "Documentos/ai_hunting" / local), todos)

    def test_claude_config_dir_del_perfil_personal_no_desvia_lo_de_claude(self):
        extra = {"CLAUDE_CONFIG_DIR": str(self.home / ".claude-personal")}
        code = self.code()
        self.run_cli("aplicar", code, extra=extra)
        project = str(self.home / "Documentos/ai_hunting")
        for f in (self.global_config, self.personal_config):
            self.assertNotIn("railway", self.read(f)["mcpServers"])
            self.assertIn("railway", self.read(f)["projects"][project]["mcpServers"])
        self.run_cli("deshacer", extra=extra)
        for f in (self.global_config, self.personal_config):
            self.assertIn("railway", self.read(f)["mcpServers"])
            self.assertFalse(any(p.get("mcpServers") for p in self.read(f)["projects"].values()))

    def test_settings_con_json_roto_no_se_toca(self):
        self.settings.write_bytes(b'{"enabledPlugins": ')
        before = self.settings.read_bytes()
        self.run_cli("ver", ok=False)
        self.run_cli("aplicar", "abc", ok=False)
        self.assertEqual(self.settings.read_bytes(), before)
        self.assertFalse(self.state.exists())


if __name__ == "__main__":
    unittest.main()
