# % de cuota que movió cada sesión de Codex, según los rate_limits que ella misma registró.
import json,glob,os,collections,statistics as st
rows=[]
for f in glob.glob(os.path.expanduser('~/.codex/sessions/2026/1[12]/**/*.jsonl'),recursive=True):
    model=eff=None;pts=[];cwd=''
    for l in open(f,errors='replace'):
        if '"rate_limits"' in l or '"turn_context"' in l:
            try:o=json.loads(l)
            except Exception:continue
            p=o.get('payload') or {}
            if o.get('type')=='turn_context': model=p.get('model');eff=p.get('effort');cwd=p.get('cwd') or cwd
            r=p.get('rate_limits')
            if r and r.get('limit_id')=='codex' and r.get('primary'):
                a=r['primary'];b=r.get('secondary') or {}
                pts.append((o['timestamp'],a.get('used_percent'),a.get('resets_at'),a.get('window_minutes'),b.get('used_percent'),b.get('resets_at'),b.get('window_minutes')))
    if pts: rows.append((f,model,eff,cwd,pts))
print('sesiones',len(rows)); print(rows[-1][4][-1])
def d(pts,i,j):
    t=0
    for a,b in zip(pts,pts[1:]):
        if a[i] is None or b[i] is None: continue
        if a[j] and b[j] and abs(a[j]-b[j])<120: t+=max(0,b[i]-a[i])
        else: t+=b[i]
    return t
g=collections.defaultdict(list)
for f,m,e,c,p in rows: g[(m,e)].append((d(p,1,2),d(p,4,5)))
for k,v in sorted(g.items(),key=lambda x:-len(x[1])):
    x=sorted(a for a,_ in v);y=sorted(b for _,b in v);q=lambda s,p:s[min(len(s)-1,int(len(s)*p))]
    print(k,'n',len(v),'5h med',st.median(x),'p75',q(x,.75),'p90',q(x,.9),'max',x[-1],'| sem med',st.median(y),'p90',q(y,.9),'max',y[-1])
print('=== sin superposición, >=2 min')
from datetime import datetime as D
ts=lambda s:D.fromisoformat(s.replace('Z','+00:00')).timestamp()
iv=[(ts(p[0][0]),ts(p[-1][0])) for *_,p in rows]
g=collections.defaultdict(list);solap=0
for i,(f,m,e,c,p) in enumerate(rows):
    a,b=iv[i]
    if b-a<120: continue
    if any(j!=i and iv[j][0]<b and iv[j][1]>a and iv[j][1]-iv[j][0]>=60 for j in range(len(iv))): solap+=1;continue
    g[(m,e)].append((d(p,1,2),d(p,4,5),(b-a)/60))
print('con superposición, descartadas:',solap)
for k,v in sorted(g.items(),key=lambda x:-len(x[1])):
    x,y,z=(sorted(t[i] for t in v) for i in range(3))
    print(k,'n',len(v),'5h med',st.median(x),'p90',q(x,.9),'max',x[-1],'| sem med',st.median(y),'p90',q(y,.9),'max',y[-1],'| min med',round(st.median(z)),'p90',round(q(z,.9)))
print('ventanas',collections.Counter((p[-1][3],p[-1][6]) for *_,p in rows)); print('desde',min(r[4][0][0] for r in rows),'hasta',max(r[4][-1][0] for r in rows))
print('reset semanal',D.fromtimestamp(1798322724))
