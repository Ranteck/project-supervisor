"""API de Claude y de Codex simulada, más dos receptores OTLP que guardan los pedidos crudos.

Uso: api-simulada.py <salida.jsonl> <puerto api> <puerto colector> <puerto ajeno>. Nota de relevamiento: el paso 3 la reemplaza.
"""
import json,sys,gzip,zlib
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
out=sys.argv[1]; api,good,evil=map(int,sys.argv[2:5])
class H(BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a):pass
    def body(s):
        if 'chunked' in (s.headers.get('Transfer-Encoding') or ''):
            b=b''
            while (n:=int(s.rfile.readline().split(b';')[0],16)): b+=s.rfile.read(n); s.rfile.readline()
            s.rfile.readline()
        else: b=s.rfile.read(int(s.headers.get('Content-Length') or 0))
        return gzip.decompress(b) if s.headers.get('Content-Encoding')=='gzip' else b
    def send(s,b,t='application/json',c=200):
        s.send_response(c);s.send_header('Content-Type',t);s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
    def rec(s,b):
        with open(out,'a') as f:f.write(json.dumps({'port':s.server.server_port,'m':s.command,'path':s.path,'h':dict(s.headers),'b':b.decode('utf8','replace')})+'\n')
    def do_GET(s): s.send(b'{"data":[],"models":[]}')
    def do_POST(s):
        b=s.body()
        if s.server.server_port!=api: s.rec(b); return s.send(b'{}')
        j=json.loads(b or b'{}'); sse=lambda evs:s.send(''.join(f'event: {e["type"]}\ndata: {json.dumps(e)}\n\n' for e in evs).encode(),'text/event-stream')
        if s.path.startswith('/v1/messages'):
            if 'count_tokens' in s.path: return s.send(b'{"input_tokens":5}')
            done='tool_result' in json.dumps(j.get('messages'))
            tools=j.get('tools') or []
            blk=({'type':'text','text':''},{'type':'text_delta','text':'SENUELO_RESP'}) if done or not tools else ({'type':'tool_use','id':'toolu_1','name':'Bash','input':{}},{'type':'input_json_delta','partial_json':json.dumps({'command':'echo SENUELO_ARG; echo SENUELO_%s'%'TOOL','description':'x'})})
            sse([{'type':'message_start','message':{'id':'msg_1','type':'message','role':'assistant','model':j['model'],'content':[],'stop_reason':None,'usage':{'input_tokens':100,'output_tokens':1}}},
             {'type':'content_block_start','index':0,'content_block':blk[0]},{'type':'content_block_delta','index':0,'delta':blk[1]},{'type':'content_block_stop','index':0},
             {'type':'message_delta','delta':{'stop_reason':'end_turn' if blk[0]['type']=='text' else 'tool_use'},'usage':{'output_tokens':20}},{'type':'message_stop'}])
        elif s.path.endswith('/responses'):
            done=any(str(i.get('type','')).endswith('_call_output') for i in j.get('input',[]) if isinstance(i,dict))
            if 'auto-review' in j.get('model','') : item={'type':'message','role':'assistant','id':'g1','content':[{'type':'output_text','text':json.dumps({'risk_level':'low','user_authorization':'high','outcome':'allow','rationale':'ok','risk_score':1,'evidence':[]})}]}
            elif done: item={'type':'message','role':'assistant','id':'m1','content':[{'type':'output_text','text':'SENUELO_RESP'}]}
            else: item={'type':'custom_tool_call','id':'f1','call_id':'c1','name':'exec','input':'const r = await tools.exec_command({cmd:"echo SENUELO_ARG; echo SENUELO_TOOL"}); text(r.output);'}
            sse([{'type':'response.created','response':{'id':'r1'}},{'type':'response.output_item.done','output_index':0,'item':item},
             {'type':'response.completed','response':{'id':'r1','usage':{'input_tokens':100,'input_tokens_details':{'cached_tokens':10},'output_tokens':20,'output_tokens_details':{'reasoning_tokens':5},'total_tokens':120}}}])
        else: s.send(b'{}')
ss=[ThreadingHTTPServer(('127.0.0.1',p),H) for p in(api,good,evil)]
for x in ss[1:]:Thread(target=x.serve_forever,daemon=True).start()
ss[0].serve_forever()
