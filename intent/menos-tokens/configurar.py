#!/usr/bin/env python3
"""Con ver muestra los cambios de la lista aprobada y su código; aplicar <código> los hace
y guarda una vuelta atrás por entrada; deshacer los revierte. Aplicar y deshacer van en una
terminal fuera de Claude Code."""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile


OFFICIAL = "claude-plugins-official"
CODEX = "codex@openai-codex"
PROFILES = (".claude", ".claude-personal")
BASE_PLUGINS = (
    "project-supervisor@project-supervisor", "superpowers@" + OFFICIAL,
    "pr-review-toolkit@" + OFFICIAL, "claude-mem@thedotmack",
    "security-guidance@" + OFFICIAL, "ponytail@ponytail",
    "remember@" + OFFICIAL, "cc-plugin-you-should-know@builtin",
)
OFF_PLUGINS = tuple(name + "@" + OFFICIAL for name in (
    "amd-skills", "atomic-agents", "claude-md-management", "code-simplifier",
    "commit-commands", "feature-dev", "frontend-design", "skill-creator",
    "superdesign", "ui-theme-designer", "context7", "claude-security",
    "hookify", "ralph-loop", "explanatory-output-style", "learning-output-style",
    "chrome-devtools-mcp", "desktop-commander", "claude-code-setup", "code-review",
    "typescript-lsp", "pyright-lsp", "rust-analyzer-lsp", "modern-web-guidance",
)) + tuple(name + "@trailofbits" for name in (
    "insecure-defaults", "mutation-testing", "property-based-testing",
    "supply-chain-risk-auditor", "testing-handbook-skills",
)) + (
    "supabase@anthropic-plugin-directory", "telegram@anthropic-plugin-directory",
    "ui-ux-pro-max@ui-ux-pro-max-skill", "modern-web-guidance@googlechrome",
)
PROJECTS = {
    "Proyectos/trading-engine_v3": ("property-based-testing@trailofbits", "mutation-testing@trailofbits"),
    "Proyectos/project-supervisor": (),
    "Documentos/ai_hunting": ("chrome-devtools-mcp@" + OFFICIAL, "modern-web-guidance@googlechrome"),
    "Documentos/Flock/Dani OS/flock-validate": (),
    "Proyectos/website-personal": (),
    "Proyectos/backoffice-flock": (),
    "Proyectos/hex-notion": (),
    ".": (),
    ".orca/bots/supervisor": ("desktop-commander@" + OFFICIAL,),
    "Documentos/Flock/Dani OS/flock-agents-os": (),
    "Proyectos/Rastro-dev": (),
    "Documentos/Hunting de ai": (),
    "Proyectos/strong-mode": (),
    "Proyectos/strong-mode-tsconfig": (),
    "Proyectos/Linux/umbriel-dotfiles-desktop": (),
    "Proyectos/Linux/hyprland-config/agent-sync": (),
    "Proyectos/rebake": (),
    "Proyectos/whispy": (),
    "Proyectos/ldtray": (),
    "Proyectos/house-rules": (),
    "Proyectos/daily-flock": (),
    "Proyectos/skills/ai-native-sdlc": (),
    "Proyectos/repo-de-repos": (),
    "Documentos/Flock": (),
}
LANGUAGES = {
    "typescript-lsp": (
        "Documentos/Flock/Dani OS/flock-agents-os", "Proyectos/trading-engine_v3",
        "Documentos/ai_hunting", "Documentos/Flock/Dani OS/flock-validate",
        "Proyectos/Rastro-dev", "Documentos/Hunting de ai", "Proyectos/strong-mode",
        "Proyectos/strong-mode-tsconfig", "Proyectos/project-supervisor", "Proyectos/website-personal",
    ),
    "pyright-lsp": (
        "Proyectos/project-supervisor", "Proyectos/Linux/umbriel-dotfiles-desktop",
        "Proyectos/Linux/hyprland-config/agent-sync", "Proyectos/trading-engine_v3",
    ),
    "rust-analyzer-lsp": ("Proyectos/rebake", "Proyectos/whispy", "Proyectos/ldtray"),
}
PROJECT_MCP = {
    "railway": ("Documentos/ai_hunting",),
    "id-brain": ("Documentos/Flock/Dani OS/flock-validate", "Proyectos/backoffice-flock"),
    "taskflowhub": ("Documentos/Flock/Dani OS/flock-validate", "Proyectos/website-personal"),
    "hex": ("Proyectos/hex-notion", "."),
}
CONNECTORS = (
    "Claude Docs", "github", "Microsoft 365", "Claude Academy", "Slack", "LunarCrush",
    "Crypto.com", "Scholar Gateway", "Mermaid Chart", "Google Drive", "Gmail", "Vercel",
    "Google Calendar",
)
SYNCED_MCP = {
    "product-management": (
        "slack", "linear", "asana", "monday", "clickup", "atlassian", "notion",
        "figma", "amplitude", "amplitude-eu", "pendo", "intercom", "fireflies",
        "google calendar", "gmail", "similarweb",
    ),
    "engineering": (
        "slack", "linear", "asana", "atlassian", "notion", "github", "pagerduty",
        "datadog", "google calendar", "gmail",
    ),
}


class ConfigError(Exception):
    pass


class ConcurrentWrite(ConfigError):
    pass


# Operación en curso de apply/undo, para nombrarla si falla con algo inesperado.
active = {}


def file_bytes(path):
    try:
        return path.read_bytes()
    except FileNotFoundError:
        return None


def read_snapshot(path):
    try:
        snapshot = file_bytes(path)
        data = json.loads(snapshot.decode()) if snapshot is not None else {}
    except (OSError, ValueError) as exc:
        raise ConfigError(f"No se puede leer {path}") from exc
    if not isinstance(data, dict):
        raise ConfigError(f"Formato inválido en {path}")
    return data, snapshot


def read(path):
    return read_snapshot(path)[0]


def write(path, data, mode=None, *, expected=...):
    path = path.resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    if mode is None:
        mode = stat.S_IMODE(path.stat().st_mode) if path.exists() else 0o600
    with tempfile.NamedTemporaryFile(
        mode="w", dir=path.parent, delete=False, encoding="utf-8"
    ) as stream:
        temporary = Path(stream.name)
        try:
            os.fchmod(stream.fileno(), mode)
            json.dump(data, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
            # Riesgo aceptado: otra sesión puede escribir entre esta comprobación y el rename.
            if expected is not ... and file_bytes(path) != expected:
                raise ConcurrentWrite(f"Cambió durante la escritura: {path}")
            os.replace(temporary, path)
            # Persistir también el rename, en todo write, antes de seguir.
            descriptor = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
            try:
                os.fsync(descriptor)
            finally:
                os.close(descriptor)
        finally:
            temporary.unlink(missing_ok=True)


def mcp_file(home, profile):
    return home / (".claude.json" if profile == ".claude" else profile + "/.claude.json")


def settings_file(home, profile, scope, project):
    if scope == "user":
        return home / profile / "settings.json"
    return Path(project) / ".claude" / ("settings.json" if scope == "project" else "settings.local.json")


def value_at(data, group, key):
    if group == "deniedMcpServers":
        return [item for item in data.get(group, []) if item.get("serverName") == key]
    entries = data.get(group, {})
    return [entries[key]] if key in entries else []


def scope_entries(home, profile):
    data = read(home / profile / "plugins/installed_plugins.json")
    return data.get("plugins", {}).get(CODEX, [])


def scope_installed(home, op):
    return any(
        entry["scope"] == op["scope"] and
        (op["scope"] == "user" or entry.get("projectPath") == op["project"])
        for entry in scope_entries(home, op["profile"])
    )


def current(home, op):
    kind = op["kind"]
    if kind == "codex":
        return [True] if scope_installed(home, op) else []
    data = read(Path(op["file"]))
    if kind == "settings":
        return value_at(data, op["group"], op["key"])
    if op["scope"] == "local":
        data = data.get("projects", {}).get(op["project"], {})
    return value_at(data, "mcpServers", op["key"])


def label(op):
    if op["kind"] == "settings":
        return f'{op["file"]} {op["group"]}.{op["key"]}'
    return f'{op["profile"]} {op["file"]} {op["scope"]} {op["project"]} {op["key"]}'


def plan(home):
    operations = []
    codex_settings = {}
    existing_mcp = []
    files = {}

    def setting(path, group, key, after):
        data = read(path)
        before = value_at(data, group, key)
        if before == after:
            return
        files.setdefault(str(path), {
            "exists": path.exists(), "groups": [g for g in ("enabledPlugins", "deniedMcpServers") if g in data],
        })
        operations.append({"kind": "settings", "file": str(path), "group": group,
                           "key": key, "before": before, "after": after})

    for profile in PROFILES:
        path = home / profile / "settings.json"
        for key in BASE_PLUGINS:
            setting(path, "enabledPlugins", key, [True])
        for key in OFF_PLUGINS:
            setting(path, "enabledPlugins", key, [False])
        for plugin, names in SYNCED_MCP.items():
            for name in names:
                key = f"plugin:{plugin}:{name}"
                if not value_at(read(path), "deniedMcpServers", key):
                    setting(path, "deniedMcpServers", key, [{"serverName": key}])

    for project, plugins in PROJECTS.items():
        path = home / project / ".claude/settings.local.json"
        for key in plugins:
            setting(path, "enabledPlugins", key, [True])
        for language, projects in LANGUAGES.items():
            if project in projects:
                setting(path, "enabledPlugins", language + "@" + OFFICIAL, [True])
        for connector in CONNECTORS:
            if project == "Proyectos/hex-notion" and connector == "Google Calendar":
                continue
            key = "claude.ai " + connector
            if not value_at(read(path), "deniedMcpServers", key):
                setting(path, "deniedMcpServers", key, [{"serverName": key}])

    removals = []
    for profile in PROFILES:
        path = mcp_file(home, profile)
        data = read(path)
        for name, projects in PROJECT_MCP.items():
            if name == "hex" and profile == ".claude":
                continue
            before = value_at(data, "mcpServers", name)
            if not before:
                continue
            for project in projects:
                directory = str((home / project).resolve())
                op = {"kind": "mcp", "profile": profile, "file": str(path), "scope": "local",
                      "project": directory, "key": name, "before": [], "after": before}
                local = current(home, op)
                if local:
                    existing_mcp.append({**op, "before": local, "after": local})
                else:
                    operations.append(op)
            removals.append({"kind": "mcp", "profile": profile, "file": str(path), "scope": "user",
                             "project": str(home), "key": name, "before": before, "after": []})
    operations.extend(removals)

    for profile in PROFILES:
        for entry in scope_entries(home, profile):
            scope = entry["scope"]
            if scope not in ("user", "project", "local"):
                raise ConfigError("Ámbito inválido en installed_plugins.json")
            project = str(home) if scope == "user" else entry["projectPath"]
            if not Path(project).resolve().is_relative_to(home):
                raise ConfigError("Proyecto de codex fuera del home indicado")
            path = settings_file(home, profile, scope, project)
            if str(path) not in codex_settings:
                data = read(path)
                files.setdefault(str(path), {
                    "exists": path.exists(), "groups": [g for g in ("enabledPlugins", "deniedMcpServers") if g in data],
                })
                codex_settings[str(path)] = {
                    "kind": "settings", "file": str(path), "group": "enabledPlugins", "key": CODEX,
                    "before": value_at(data, "enabledPlugins", CODEX), "after": [],
                }
            operations.append({"kind": "codex", "profile": profile, "scope": scope,
                               "project": project, "file": str(path), "key": CODEX,
                               "before": [True], "after": []})
    return {"operations": operations, "files": files, "existing_mcp": existing_mcp,
            "codex_settings": list(codex_settings.values())}


def code_for(change):
    return hashlib.sha256(json.dumps(change, sort_keys=True).encode()).hexdigest()


def show(change):
    for op in change["operations"] + change["codex_settings"]:
        if op["kind"] == "codex":
            action = "desinstalar"
        elif op["kind"] == "mcp":
            action = "agregar" if op["after"] else "quitar"
        elif op["group"] == "deniedMcpServers":
            action = "bloquear"
        elif not op["after"]:
            action = "quitar"
        else:
            action = "prender" if op["after"] == [True] else "apagar"
        print(f"{action}: {label(op)}")
    for op in change["existing_mcp"]:
        print(f"conservar: {label(op)}")
    print("Código:", code_for(change))


def call_claude(home, op, args, value=None):
    env = dict(os.environ, HOME=str(home))
    if op["profile"] == ".claude":
        env.pop("CLAUDE_CONFIG_DIR", None)
    else:
        env["CLAUDE_CONFIG_DIR"] = str(home / op["profile"])
    try:
        result = subprocess.run(
            ["claude", *args, "--scope", op["scope"]], cwd=op["project"],
            env=env, input=json.dumps(value) if value is not None else "",
            text=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            timeout=120,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ConfigError(f"Falló claude: {label(op)}") from exc
    if result.returncode:
        raise ConfigError(f"Falló claude: {label(op)} (código {result.returncode})")


def set_entry(op, target, expected, *, undo=False):
    path = Path(op["file"])
    group, key = op["group"], op["key"]
    for attempt in range(3):
        data, snapshot = read_snapshot(path)
        actual = value_at(data, group, key)
        if actual == target:
            return True
        if actual != expected:
            if undo:
                print(f"Cambió después; se conserva: {label(op)}")
                return False
            raise ConfigError(f"Cambió desde la aprobación: {label(op)}")
        if group == "deniedMcpServers":
            entries = data.get(group, [])
            data[group] = [entry for entry in entries if entry.get("serverName") != key] + target
        else:
            entries = data.setdefault(group, {})
            if target:
                entries[key] = target[0]
            else:
                entries.pop(key, None)
        try:
            write(path, data, expected=snapshot)
            return True
        except ConcurrentWrite:
            if attempt == 2:
                raise


def change_entry(home, op, target, *, undo=False):
    if op["kind"] == "settings":
        expected = op["after"] if undo else op["before"]
        if not set_entry(op, target, expected, undo=undo):
            return
    elif op["kind"] == "mcp":
        if target:
            call_claude(home, op, ["mcp", "add-json", op["key"], "-"], target[0])
        else:
            call_claude(home, op, ["mcp", "remove", op["key"]])
    else:
        args = ["plugin", "install" if target else "uninstall", CODEX]
        if not target:
            args.append("--keep-data")
        call_claude(home, op, args)
    if current(home, op) != target:
        raise ConfigError(f"No se confirmó el cambio: {label(op)}")


def cleanup_settings(files):
    for name, original in files.items():
        path = Path(name).resolve()
        for attempt in range(3):
            data, snapshot = read_snapshot(path)
            modified = False
            for group in ("enabledPlugins", "deniedMcpServers"):
                if group in data and group not in original["groups"] and not data[group]:
                    del data[group]
                    modified = True
            try:
                if not data and not original["exists"]:
                    if file_bytes(path) != snapshot:
                        raise ConcurrentWrite(f"Cambió durante la escritura: {path}")
                    path.unlink(missing_ok=True)
                elif modified:
                    write(path, data, expected=snapshot)
                break
            except ConcurrentWrite:
                if attempt == 2:
                    raise


def shared_codex(home, op, others):
    return op["kind"] == "codex" and any(
        other["kind"] == "codex" and other["profile"] != op["profile"] and
        other["scope"] == op["scope"] and other["project"] == op["project"] and
        (home / other["profile"] / "plugins").resolve() ==
        (home / op["profile"] / "plugins").resolve()
        for other in others
    )


def check_codex_settings(home, change, started, completed):
    operations = change["operations"]
    for setting in change["codex_settings"]:
        indices = [index for index, op in enumerate(operations)
                   if op["kind"] == "codex" and op["file"] == setting["file"]]
        if any(index < completed for index in indices):
            allowed = (setting["after"],)
        elif any(index < started or (
            shared_codex(home, operations[index], operations[:started]) and
            current(home, operations[index]) == operations[index]["after"]
        ) for index in indices):
            allowed = (setting["before"], setting["after"])
        else:
            allowed = (setting["before"],)
        if current(home, setting) not in allowed:
            raise ConfigError(f"Cambió desde la aprobación: {label(setting)}")


def apply(home, journal, state, change):
    started = state.get("started", 0)
    completed = state.get("completed", 0)
    operations = change["operations"]
    check_codex_settings(home, change, started, completed)
    for index, op in enumerate(operations):
        allowed = (op["after"],) if index < completed else (op["before"],)
        if completed <= index < started or (
            index >= started and shared_codex(home, op, operations[:started])
        ):
            allowed = (op["before"], op["after"])
        if current(home, op) not in allowed:
            raise ConfigError(f"Cambió desde la aprobación: {label(op)}")
    for op in change["existing_mcp"]:
        if current(home, op) != op["before"]:
            raise ConfigError(f"Cambió desde la aprobación: {label(op)}")
    if not journal.exists():
        state = {"change": change, "started": 0, "completed": 0}
        write(journal, state, 0o600)
    for index in range(completed, len(operations)):
        op = operations[index]
        active["op"] = op
        if op["kind"] == "codex":
            check_codex_settings(home, change, state["started"], state["completed"])
        if op["kind"] == "mcp" and op["scope"] == "user":
            for local in operations + change["existing_mcp"]:
                if (local["kind"] == "mcp" and local["scope"] == "local" and
                        current(home, local) != local["after"]):
                    raise ConfigError(f"No se confirmó el alta local: {label(local)}")
        actual = current(home, op)
        if index >= started and actual != op["before"] and not (
            actual == op["after"] and shared_codex(home, op, operations[:index])
        ):
            raise ConfigError(f"Cambió desde la aprobación: {label(op)}")
        state["started"] = index + 1
        write(journal, state, 0o600)
        if actual != op["after"]:
            if actual != op["before"]:
                raise ConfigError(f"Cambió desde la aprobación: {label(op)}")
            change_entry(home, op, op["after"])
        if op["kind"] == "codex":
            if actual == op["after"]:
                # El registro puede haberse actualizado antes de guardar settings.
                for setting in change["codex_settings"]:
                    if setting["file"] == op["file"]:
                        set_entry(setting, setting["after"], setting["before"])
            check_codex_settings(home, change, index + 1, index + 1)
        state["completed"] = index + 1
        write(journal, state, 0o600)
    print("Configuración aplicada.")


def undo(home, journal, state):
    change = state["change"]
    operations = change["operations"][:state["started"]]
    # El CLI reinstala codex habilitándolo; conservar incluso un false anterior.
    if "codex_restore" not in state:
        restore = []
        removed = {op["file"] for op in operations
                   if op["kind"] == "codex" and current(home, op) == op["after"]}
        for op in change["codex_settings"]:
            if op["file"] not in removed and not any(
                candidate["file"] == op["file"] and
                shared_codex(home, candidate, operations) and
                current(home, candidate) == candidate["after"]
                for candidate in change["operations"][state["started"]:]
            ):
                continue
            actual = current(home, op)
            if op["file"] not in removed and actual != op["after"]:
                continue
            if actual != op["after"]:
                print(f"Cambió después; se conserva: {label(op)}")
            restore.append({"op": op, "target": op["before"] if actual == op["after"] else actual})
        state["codex_restore"] = restore
        state["undo_remaining"] = len(operations)
        write(journal, state, 0o600)
    for index in range(state["undo_remaining"] - 1, -1, -1):
        op = operations[index]
        active["op"] = op
        actual = current(home, op)
        if actual == op["after"]:
            state["undo_inflight"] = index
            write(journal, state, 0o600)
            change_entry(home, op, op["before"], undo=True)
        elif actual != op["before"] or (
            index < state["completed"] and state.get("undo_inflight") != index and
            not shared_codex(home, op, operations[index + 1:])
        ):
            print(f"Cambió después; se conserva: {label(op)}")
        state.pop("undo_inflight", None)
        state["undo_remaining"] = index
        write(journal, state, 0o600)
    while state["codex_restore"]:
        item = state["codex_restore"][0]
        op, target = item["op"], item["target"]
        active["op"] = op
        actual = current(home, op)
        if actual != target:
            set_entry(op, target, actual, undo=True)
        state["codex_restore"].pop(0)
        write(journal, state, 0o600)
    touched = {op["file"] for op in operations if op["kind"] in ("settings", "codex")}
    cleanup_settings({k: v for k, v in change["files"].items() if k in touched})
    journal.rename(journal.with_name("deshecho-" + code_for(change) + ".json"))
    print("Vuelta atrás terminada.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("ver", "aplicar", "deshacer"))
    parser.add_argument("code", nargs="?")
    parser.add_argument("--home", type=Path, default=Path.home())
    args = parser.parse_args()
    home = args.home.resolve()
    active.clear()
    directory = home / ".local/state/supervisar/menos-tokens"
    journal = directory / "copia.json"
    working = False
    try:
        if args.action != "ver" and "CLAUDECODE" in os.environ:
            # El claude real rechaza `mcp add-json -` dentro de Claude Code y quedaría a medias.
            raise ConfigError("Corré aplicar y deshacer en una terminal fuera de Claude Code")
        if args.action == "aplicar":
            lista = Path(__file__).with_name("lista.md").read_text()
            if not any(line.startswith("Estado: aceptado") for line in lista.splitlines()):
                raise ConfigError("La lista no está aceptada")
        state = read(journal)
        change = state["change"] if state else plan(home)
        if args.action == "ver":
            show(change)
            if state:
                print("Deshacer en curso." if "codex_restore" in state else
                      f"Aplicadas: {state['completed']} de {len(change['operations'])}")
            return 0
        if args.action == "deshacer" and not state:
            print("No hay cambios para deshacer.")
            return 0
        if args.action == "aplicar" and args.code != code_for(change):
            raise ConfigError("Código incorrecto o cambios distintos; ejecutá ver")
        directory.mkdir(parents=True, exist_ok=True, mode=0o700)
        os.chmod(directory, 0o700)
        fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
            state = read(journal)
            change = state["change"] if state else plan(home)
            working = True
            if args.action == "aplicar":
                if args.code != code_for(change) or "codex_restore" in state:
                    raise ConfigError("Cambió la operación; ejecutá ver o terminá deshacer")
                apply(home, journal, state, change)
            elif state:
                undo(home, journal, state)
        finally:
            os.close(fd)
        return 0
    except ConfigError as exc:
        print(str(exc), file=sys.stderr)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        # Una excepción inesperada puede incluir valores de configuración: solo el tipo y el errno.
        errno = getattr(exc, "errno", None)
        if "op" in active:
            print(f"Falló {label(active['op'])}: {type(exc).__name__}"
                  + (f" (errno {errno})" if errno else ""), file=sys.stderr)
        else:
            print("No se pudo completar la operación de configuración.", file=sys.stderr)
    if working and read(journal).get("started"):
        print("Quedó a medias: repetí aplicar con el mismo código o corré deshacer."
              if args.action == "aplicar" else "Quedó a medias: repetí deshacer.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
