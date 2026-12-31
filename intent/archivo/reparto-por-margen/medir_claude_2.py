# Paso 2: relaciona ese uso con los puntos de cuota (medicion.md). Uso: medir_claude_2.py <salida.json>
import json,os,glob,collections,sys
import numpy as np
from datetime import datetime,timedelta
P=lambda s:datetime.fromisoformat(s.replace('Z','+00:00'))
PR={'fable':(8,10,16,.2,40),'opus':(4,5,8,.2,20),'sonnet':(2,2.5,4,.1,10),'haiku':(.1,.125,.2,.01,.5)}
R=[]
for ts,_,m,i,w5,w1,cr,o,f,k in json.load(open(sys.argv[1])):
    fam=next((x for x in PR if x in (m or '')),None)
    if not fam: continue
    p=PR[fam]; R.append((P(ts),fam,k,f,(i*p[0]+w5*p[1]+w1*p[2]+cr*p[3]+o*p[4])/1e6))
R.sort()
Q=[]
for f in sorted(glob.glob(os.path.expanduser('~/.local/state/supervisar-control/cuotas/*.jsonl'))):
    for l in open(f):
        r=json.loads(l)
        if r['bolsa']=='claude-personal' and r.get('codigo')=='ok': Q.append((P(r['hora']),r['ventanas']))
# por ventana de 5 h (misma renovación): puntos usados contra costo
V=collections.OrderedDict()
for t,w in Q:
    h=w.get('5h')
    if h and h['renueva']: V.setdefault(h['renueva'][:15],[]).append((t,h['libre'],P(h['renueva'])))
X=[];Y=[];cens=0
import bisect
T=[r[0] for r in R]
for k,v in V.items():
    a,b=v[0][2]-timedelta(hours=5),v[-1][0]
    libre=min(x[1] for x in v)
    c=collections.Counter()
    fin=b
    if libre<=1: # censurada: cortar en la primera lectura a <=1
        fin=next(x[0] for x in v if x[1]<=1); cens+=1
    for r in R[bisect.bisect_left(T,a):bisect.bisect_right(T,fin)]: c[r[1]]+=r[4]
    X.append([c[x] for x in ('fable','opus','sonnet')]);Y.append(100-libre)
X=np.array(X);Y=np.array(Y,float)
tot=X.sum(1);k=(tot@Y)/(tot@tot);r2=1-((Y-k*tot)**2).sum()/((Y-Y.mean())**2).sum()
print('ventanas',len(Y),'llegaron a 0-1:',cens,'puntos por USD',round(k,2),'R2',round(r2,2))
s,*_=np.linalg.lstsq(X,Y,rcond=None);print('puntos por USD por familia (fable,opus,sonnet)',s.round(2),'R2',round(1-((Y-X@s)**2).sum()/((Y-Y.mean())**2).sum(),2))
for y,x in zip(Y,X): print(int(y),x.round(1),end=' | ')
print()
c=collections.Counter()
for r in R: 
    if r[0]>=P('2026-12-25T00:00:00Z'): c[(r[1],r[2])]+=r[4]
S=sum(c.values());[print(a,round(v,1),'USD',round(100*v/S),'%') for a,v in c.most_common()]
# por sesion worker
for fam in ('sonnet','fable'):
    ss=collections.Counter()
    for r in R:
        if r[1]==fam and r[2]=='worker': ss[r[3]]+=r[4]
    v=sorted(ss.values());
    print(fam,'sesiones worker',len(v),'puntos 5h: mediana',round(k*v[len(v)//2],1),'p90',round(k*v[int(.9*len(v))],1),'max',round(k*v[-1],1),'media',round(k*sum(v)/len(v),1))
# semana
drops=sum(max(0,a[1]['semana']['libre']-b[1]['semana']['libre']) for a,b in zip(Q,Q[1:]) if 'semana' in a[1] and 'semana' in b[1])
print('puntos semana por USD',round(drops/S,3))
# fable por run/sesion con hora
ss=collections.defaultdict(lambda:[None,None,0])
for r in R:
    if r[1]=='fable':
        x=ss[r[3]];x[0]=x[0] or r[0];x[1]=r[0];x[2]+=r[4]
for f,x in sorted(ss.items(),key=lambda z:z[1][0]): print(str(x[0])[5:16],str(x[1])[11:16],'puntos5h',round(k*x[2],1),'sem',round(drops/S*x[2],2))
print('\n== esperas de arquitectura')
L=[json.loads(l) for l in open(os.path.expanduser('~/.local/state/supervisar/despachos.jsonl')) if l.strip()]
TQ=[q[0] for q in Q]
for e in L:
    if e['evento']!='espera' or e['tipo']!='arquitectura': continue
    t=P(e['hora']);w=Q[bisect.bisect_right(TQ,t)-1][1];ren=P(e['renueva']);a=ren-timedelta(hours=5)
    c=collections.Counter()
    for r in R[bisect.bisect_left(T,a):bisect.bisect_right(T,t)]: c['worker sonnet' if (r[1],r[2])==('sonnet','worker') else 'subagente' if r[2]=='sub' else 'fable' if r[1]=='fable' else 'orquestadores y chats opus' if r[1]=='opus' else 'otro']+=r[4]*k
    print(e['hora'][5:16],'5h libre',w['5h']['libre'],'semana',w['semana']['libre'],{a:round(b) for a,b in c.items()},'espera h',round((ren-t).total_seconds()/3600,1))
print('ratio puntos/USD por ventana',sorted(round(y/x.sum(),2) for x,y in zip(X,Y)))
