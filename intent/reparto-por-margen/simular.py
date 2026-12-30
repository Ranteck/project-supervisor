# Repite los despachos reales de `repartir` con otras reglas de elección (medicion.md). Correr desde la raíz del repo.
import json,os,glob,collections,bisect
from datetime import datetime,timedelta
H=os.path.expanduser('~'); P=lambda s:datetime.fromisoformat(s.replace('Z','+00:00'))
HASTA=P('2026-12-30T16:43:53Z')  # último despacho medido
B=['claude-personal','codex','gemini','agy-claude-gpt']
Q=collections.defaultdict(list)
for f in sorted(glob.glob(H+'/.local/state/supervisar-control/cuotas/*.jsonl')):
    for l in open(f):
        r=json.loads(l)
        if r.get('codigo')=='ok' and P(r['hora'])<=HASTA: Q[r['bolsa']].append((P(r['hora']),r['ventanas']))
D=[json.loads(l) for l in open(H+'/.local/state/supervisar/despachos.jsonl') if l.strip()]
D=[d for d in D if d.get('evento')=='despacho' and P(d['hora'])<=HASTA]
for d in D: d['t']=P(d['hora'])
C=json.load(open('supervisar/skills/repartir/assets/reparto.json'))
W={'5h':timedelta(hours=5),'semana':timedelta(days=7)}
T={b:[a for a,_ in Q[b]] for b in B}
RES={b:{v:[c for (a,wa),(c,wc) in zip(Q[b],Q[b][1:]) if v in wa and v in wc and wc[v]['libre']>wa[v]['libre']+3] for v in W} for b in B}
def hist(b,t):
    i=bisect.bisect_right(T[b],t)-1
    return Q[b][max(i,0)][1]
def corre(regla,g,reserva):
    delta={b:{v:[] for v in W} for b in B}
    def libre(b,v,t):
        w=hist(b,t).get(v)
        if not w: return None
        r=[x for x in RES[b][v] if x<=t]; r=r[-1] if r else T[b][0]
        return min(100,max(0,w['libre']+sum(k for tt,k,vence in delta[b][v] if r<=tt<=t<vence)))
    def vence(b,v,t):
        w=hist(b,t).get(v); r=P(w['renueva']) if w and w['renueva'] else None
        return r if r and r>t else t+W[v]
    def margen(b,t):
        """libre menos lo que falta hasta renovar, en % de la ventana (semana)"""
        w=hist(b,t).get('semana'); 
        if not w: return 0
        falta=100*max(0,min(1,(P(w['renueva'])-t)/W['semana'])) if w['renueva'] else 100
        return libre(b,'semana',t)-falta
    def ritmo(b,t):
        w=hist(b,t);r=[]
        for v in W:
            if v in w:
                f=max(.1,min(1,(P(w[v]['renueva'])-t)/W[v])) if w[v]['renueva'] else 1
                r.append(libre(b,v,t)/f)
        return min(r) if r else 0
    cuenta=collections.Counter();espera=0;igual=0;elegibles=0;minimo={b:{'5h':101,'semana':101} for b in B}
    for d in D:
        t=d['t']; act=d['bolsa']; tipo=C['tipos'][d['tipo']]
        fijo=d.get('fijado_por') or 'reusa' in d['motivo'] or d['tipo'].startswith('concilio') or d['tipo']=='arquitectura'
        el=act
        if not fijo:
            elegibles+=1
            el=None
            for n in ([tipo['nivel'],'bajo'] if tipo['baja'] else [tipo['nivel']]):
                ok=[]
                for b in C['orden']:
                    bb=C['bolsas'][b]
                    if n not in bb or (b=='claude-personal' and not d['sonnet_alcanza']): continue
                    m=dict(C['niveles'][n]['minimo'])
                    if b=='claude-personal': m={v:max(m[v],bb['minimo_propio'][v]) for v in m}
                    if b=='codex' and reserva: m={v:max(m[v],reserva[v]) for v in m}
                    if all((l:=libre(b,v,t)) is None or l>=m[v] for v in m): ok.append(b)
                if ok:
                    el=ok[0] if regla=='orden' else max(ok,key=lambda b:(margen(b,t) if regla=='margen' else ritmo(b,t)))
                    break
            if el is None: espera+=1; el='espera'
            igual+=el==act
        cuenta[el]+=1
        if el!=act:
            for v in W:
                delta[act][v].append((t,g[act][v],vence(act,v,t)))
                if el in g: delta[el][v].append((t,-g[el][v],vence(el,v,t)))
    # estado simulado durante todo el periodo
    out={}
    for b in B:
        xs=[a for a in T[b] if a>=D[0]['t']]
        s=[libre(b,'semana',a) for a in xs]; h=[libre(b,'5h',a) for a in xs]
        h=[100 if x is None else x for x in h]; s=[100 if x is None else x for x in s]
        out[b]=(min(s),round(100*sum(x<10 for x in s)/len(s)),round(100*sum(x<35 for x in h)/len(h)),round(100*sum(x<=1 for x in h)/len(h)))
    print(f'{regla:7} reserva={reserva}',dict(cuenta),'esperas',espera,f'igual al real {igual}/{elegibles}')
    for b in B: print('     ',b,'semana min %d, semana<10: %d%%, 5h<35: %d%%, 5h<=1: %d%% del tiempo'%out[b])
g1={'claude-personal':{'5h':3,'semana':.25},'codex':{'5h':12,'semana':2.24},'gemini':{'5h':3.4,'semana':1.05},'agy-claude-gpt':{'5h':29,'semana':17}}

def causa(l): return ('fijado' if l.get('fijado_por') else 'reusa' if 'reusa' in l['motivo'] else 'concilio' if 'concilio' in l['tipo'] else 'sonnet no alcanza' if not l['sonnet_alcanza'] else 'claude sin margen')
cx=[d for d in D if d['bolsa']=='codex']; print('codex por causa',collections.Counter(map(causa,cx)))
ini=P('2026-12-25T22:52:00Z');dias=(D[-1]['t']-ini)/timedelta(days=1);print('dias con cuota de codex',round(dias,1),'gasto semanal por semana',round(204/dias*7),'despachos',len([d for d in cx if d['t']>=ini]))
R={'5h':35,'semana':30}
print('=== CON LAS RENOVACIONES REALES')
for r,res in (('orden',None),('margen',R),('ritmo',None),('ritmo',R)): corre(r,g1,res)
g2={k:dict(v) for k,v in g1.items()}; g2['claude-personal']={'5h':8,'semana':1}; g2['gemini']={'5h':6,'semana':2}
print('--- gasto pesimista de claude y gemini')
corre('margen',g2,R)
corre('ritmo',g2,R)
print('=== SIN RENOVACIONES SEMANALES ADELANTADAS (solo en su fecha)')
for b in B:
    L2=[];lib=None;prev=None;sig=None
    for t,w in Q[b]:
        w=json.loads(json.dumps(w))
        if t>=ini and 'semana' in w:
            x=w['semana']['libre']
            if lib is None: lib=x;sig=P(w['semana']['renueva']) if w['semana']['renueva'] else t+W['semana']
            else:
                if t>=sig: lib=100;sig=sig+W['semana']
                elif x<prev: lib=max(0,lib-(prev-x))
            prev=x;w['semana']={'libre':lib,'renueva':sig.isoformat()}
        L2.append((t,w))
    Q[b]=L2;print(b,'semana final',L2[-1][1].get('semana'))
RES={b:{v:[c for (a,wa),(c,wc) in zip(Q[b],Q[b][1:]) if v in wa and v in wc and wc[v]['libre']>wa[v]['libre']+3] for v in W} for b in B}
D=[d for d in D if d['t']>=ini];print('despachos',len(D),collections.Counter(d['bolsa'] for d in D))
for r,res in (('orden',None),('orden',R),('margen',R),('ritmo',R)): corre(r,g1,res)
