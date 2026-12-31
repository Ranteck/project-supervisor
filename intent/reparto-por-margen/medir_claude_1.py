# Paso 1: extrae el uso de tokens de la cuenta personal. Uso: medir_claude_1.py <salida.json>
import json,os,collections,sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
R=Path.home()/'.claude-personal/projects'
def uno(f):
    out=[];first=None
    for l in open(f,errors='replace'):
        if first is None and '"type":"user"' in l:
            first='sub' if 'subagents' in f else ('worker' if 'worker_done' in l else 'otra')
        if '"usage"' not in l or '"assistant"' not in l: continue
        try:o=json.loads(l)
        except Exception:continue
        m=o.get('message') or {};u=m.get('usage')
        if not u or o.get('timestamp','')<'2026-12-24T21': continue
        c=u.get('cache_creation') or {}
        w1=c.get('ephemeral_1h_input_tokens',0);w5=c.get('ephemeral_5m_input_tokens',0)
        if not(w1 or w5): w5=u.get('cache_creation_input_tokens',0)
        out.append((o['timestamp'],m.get('id'),m.get('model'),u.get('input_tokens',0),w5,w1,u.get('cache_read_input_tokens',0),u.get('output_tokens',0),f,first))
    return out
if __name__=='__main__':
    import time
    fs=[str(f) for f in R.rglob('*.jsonl') if f.stat().st_mtime>time.time()-7*86400]
    d={}
    with ProcessPoolExecutor() as ex:
        for rows in ex.map(uno,fs,chunksize=16):
            for r in rows: d[r[1]]=r   # último fragmento de cada mensaje
    json.dump(list(d.values()),open(sys.argv[1],'w'))
    print(len(fs),len(d),collections.Counter((r[2],r[9]) for r in d.values()).most_common(20))
