# Variante de simular.py: suma 26 corridas semanales de integridad y prueba pasar revision y adversario a otra familia. Correr desde la raíz.
import json,os,glob,collections,bisect,sys
sys.path.insert(0,'intent/archivo/reparto-por-margen')
from medir_familias import F,padres
PADRE=padres()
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
def corre(regla,g,reserva,conc=False,propio=None):
    MP=propio or C['bolsas']['claude-personal']['minimo_propio']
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
    rev=collections.Counter();integ=collections.Counter();cuenta=collections.Counter();espera=0;igual=0;elegibles=0;minimo={b:{'5h':101,'semana':101} for b in B}
    frenadas=[];hecho=[];pares=collections.Counter()
    def autores(d):
        """familias que implementaron el mismo paso en esta simulación; sin autor conocido, claude"""
        p=PADRE.get(d['tarea']); return {f for q,f in hecho if p and q==p} or {'claude'}
    for d in sorted(D+INT,key=lambda d:d['t']):
        t=d['t']
        if d['tipo']=='integridad':
            ok=all((l:=libre('codex',v,t)) is None or l>={'5h':59,'semana':9}[v] for v in W); integ['si' if ok else 'no']+=1
            if not ok: frenadas.append(t)
            if ok:
                for v in W: delta['codex'][v].append((t,-{'5h':14,'semana':2}[v],vence('codex',v,t)))
            continue
        act=d['bolsa']; tipo=C['tipos'][d['tipo']]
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
                    if b=='claude-personal': m={v:max(m[v],MP[v]) if propio is None else MP[v] for v in m}
                    if b=='codex' and reserva: r=reserva.get(n,reserva); m={v:max(m[v],r[v]) for v in m}
                    if all((l:=libre(b,v,t)) is None or l>=m[v] for v in m): ok.append(b)
                if ok and d['tipo'] in OTRA:
                    au=autores(d); ok=[b for b in ok if F[b] not in au] or ok
                if ok:
                    el=ok[0] if regla=='orden' else max(ok,key=lambda b:PUNT[regla](b,t,libre,margen,ritmo,hist))
                    break
            if el is None: espera+=1; el='espera'
            igual+=el==act
        if conc and act=='codex' and d['tipo'].startswith('concilio') and not d.get('fijado_por'):
            n=tipo['nivel'];r=reserva.get(n,reserva);m={v:max(C['niveles'][n]['minimo'][v],r[v]) for v in W}
            if any((l:=libre('codex',v,t)) is not None and l<m[v] for v in W):
                p=MP
                el='claude-personal' if d['sonnet_alcanza'] and all((l:=libre('claude-personal',v,t)) is None or l>=max(p[v],C['niveles'][n]['minimo'][v]) for v in W) else 'espera'
                cuenta['conc->'+el]+=1
        cuenta[el]+=1
        if el in F:
            if d['tipo'] in('revision','adversario'):
                p=PADRE.get(d['tarea']); con=any(p and q==p for q,_ in hecho)
                pares[d['tipo'],('misma' if F[el] in autores(d) else 'otra')+('' if con else ' (autor supuesto claude)')]+=1
            if C['tipos'][d['tipo']]['implementa']: hecho.append((PADRE.get(d['tarea']),F[el]))
        if d['tipo'] in('revision','adversario','prueba-final','seguridad'): rev[d['tipo'],el]+=1
        if el!=act:
            for v in W:
                delta[act][v].append((t,g[act][v],vence(act,v,t)))
                if el in g: delta[el][v].append((t,-g[el][v],vence(el,v,t)))
    # horas hasta la primera lectura con lugar para integridad; None: no hubo antes del último despacho
    horas=[next((round((a-t)/timedelta(hours=1),1) for a in T['codex'] if a>t and all((l:=libre('codex',v,a)) is None or l>={'5h':59,'semana':9}[v] for v in W)),None) for t in frenadas]
    # estado simulado durante todo el periodo
    out={}
    for b in B:
        xs=[a for a in T[b] if a>=D[0]['t']]
        s=[libre(b,'semana',a) for a in xs]; h=[libre(b,'5h',a) for a in xs]
        h=[100 if x is None else x for x in h]; s=[100 if x is None else x for x in s]
        out[b]=(min(s),round(100*sum(x<10 for x in s)/len(s)),round(100*sum(x<35 for x in h)/len(h)),round(100*sum(x<=1 for x in h)/len(h)))
    n=len(D); x=out
    print(f"{regla:8} {str(reserva and ('por nivel' if 'medio' in reserva else tuple(reserva.values()))):9} conc={int(conc)} codex {cuenta['codex']:3} ({100*cuenta['codex']/n:.0f}%) claude {cuenta['claude-personal']:3} gem {cuenta['gemini']:3} agy {cuenta['agy-claude-gpt']} esp {cuenta['espera']:2} | cx5h<35 {x['codex'][2]:2}% cxsem {smin(libre):.0f} gemsem {x['gemini'][0]:.0f} gem5h<35 {x['gemini'][2]}% cl5h<35 {x['claude-personal'][2]}% cl5h<21 {bajo(libre)}%",{k:v for k,v in cuenta.items() if 'conc' in k},dict(integ),'esperan horas:' if horas else '',sorted(horas,key=lambda x:(x is None,x)) if horas else '');
    print('      revision y adversario:',dict(sorted(pares.items())),{b:sum(v for (a,x),v in rev.items() if x==b and a in('revision','adversario')) for b in B})
def bajo(libre):
    z=[a for a in T['claude-personal'] if a>=D[0]['t']]; return round(100*sum((libre('claude-personal','5h',a) or 0)<21 for a in z)/len(z))
def smin(libre):
    return min(libre('codex','semana',a) for a in T['codex'] if a>=P('2026-12-25T22:55:00Z'))
PUNT={
 'margen':lambda b,t,l,m,r,h:m(b,t),
 'ritmo':lambda b,t,l,m,r,h:r(b,t),
 'claude1':lambda b,t,l,m,r,h:(b=='claude-personal',m(b,t)),
 'min2':lambda b,t,l,m,r,h:min(m(b,t),(lambda w,x:(x if x is not None else 100)-100*(max(0,min(1,(P(w['renueva'])-t)/W['5h'])) if w and w['renueva'] else 1))(h(b,t).get('5h'),l(b,'5h',t))),
}

g1={'claude-personal':{'5h':3,'semana':.25},'codex':{'5h':12,'semana':2.24},'gemini':{'5h':3.4,'semana':1.05},'agy-claude-gpt':{'5h':29,'semana':17}}

g2={k:dict(v) for k,v in g1.items()}; g2['claude-personal']={'5h':8,'semana':1}; g2['gemini']={'5h':6,'semana':2}
g3={k:dict(v) for k,v in g1.items()}; g3['claude-personal']={'5h':5.2,'semana':.43}
ini=P('2026-12-25T22:52:00Z')
def tanda(t):
    print('==',t)
    for g,n in ((g1,'base'),(g3,'claude gasta todo lo observado'),(g2,'claude y gemini ~doble')):
        print(' ',n); corre('orden',g,None)
        for r in ('claude1','margen','min2'): corre(r,g,{'5h':50,'semana':33},True)
INT=[];OTRA=()
def var(t):
    global INT,OTRA
    print('==',t,len(D))
    g={k:dict(v) for k,v in g1.items()}; g['claude-personal']={'5h':.6,'semana':.05}
    cx={n:{v:{'5h':59,'semana':9}[v]+C['niveles'][n]['gasto'][v] for v in W} for n in ('bajo','medio','alto')}
    fin=D[-1]['t']; a=max(D[0]['t'],ini) ; dias=(fin-a)/timedelta(days=1); n=round(26/7*dias)
    # corridas de integridad en momentos de trabajo real: repartidas entre los despachos
    E=[d['t'] for d in D if d['t']>=a]; I=[{'t':E[int((k+.5)*len(E)/n)],'tipo':'integridad'} for k in range(n)]
    for nom,ii,o in (('hoy',[],()),('spec',[],()),('spec + integridad',I,()),('spec, adversario a otra familia',I,('adversario',)),('spec, revision y adversario a otra familia',I,('revision','adversario'))):
        INT=ii;OTRA=o; print(nom,len(ii)); corre('orden' if nom=='hoy' else 'claude1',g,None if nom=='hoy' else cx,nom!='hoy',None if nom=='hoy' else {'5h':24,'semana':10})
var('reales')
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


var('sin')
