import sys,base64,io
from playwright.sync_api import sync_playwright
import http.server,threading,functools
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/siete3d')
class Q(http.server.ThreadingHTTPServer):pass
H.log_message=lambda *a:None
http.server.SimpleHTTPRequestHandler.log_message=lambda *a:None
s=Q(('127.0.0.1',8765),H);threading.Thread(target=s.serve_forever,daemon=True).start()
shots=[]
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    g=b.new_page();g.on('console',lambda m:print(m.text) if m.type=='error' else 0);g.on('pageerror',lambda e:print('ERR',e))
    g.goto('http://127.0.0.1:8765/test.html')
    g.evaluate("async()=>{window.f=await Fig3D.makeFigure(document.getElementById('c'),'male.bin',{keep:true})}")
    print(g.evaluate("""()=>{const o=[];for(const k of Object.keys(Fig3D.MOVES)){f.set(k);const mv=f.info(k),N=Math.round(mv.s*60*(mv.cyc?1:.5));let a=null,mx=0,w='',lo=9,lw='',ps=0;const n=['head','farmL','handL','fingL','farmR','handR','fingR','shinL','footL','toeL','shinR','footR','toeR','uarmL','uarmR','chest','hips'];
for(let i=0;i<=N;i++){f.render(i/N);const b=n.map(f.joint);b.forEach((p,j)=>{const m=p[1]-(j==0?.10:/toe|foot|hand|fing/.test(n[j])?.0:.04);if(m<lo){lo=m;lw=n[j]+'@'+(i/N).toFixed(2)}});if(a)b.forEach((p,j)=>{const d=Math.hypot(p[0]-a[j][0],p[1]-a[j][1],p[2]-a[j][2]);if(d>mx){mx=d;w=n[j]+'@'+(i/N).toFixed(2)}});a=b}
if(mv.cyc){f.render(0);const s0=n.map(f.joint);f.render(.999999);const s1=n.map(f.joint);ps=Math.max(...s0.map((p,j)=>Math.hypot(p[0]-s1[j][0],p[1]-s1[j][1],p[2]-s1[j][2])))}
if(mx>.07||lo<.005||ps>.02)o.push(k+' paso '+(mx*100).toFixed(1)+' '+w+' | piso '+(lo*100).toFixed(1)+' '+lw+' | cierre '+(ps*100).toFixed(1))}return Object.keys(Fig3D.MOVES).length+' ejercicios;'+o.join(';')}"""));b.close()
