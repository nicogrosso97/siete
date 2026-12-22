import http.server,threading,functools
from playwright.sync_api import sync_playwright
http.server.SimpleHTTPRequestHandler.log_message=lambda *a:None
s=http.server.ThreadingHTTPServer(('127.0.0.1',8770),functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/siete3d'));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.route('**/fonts.g*/**',lambda r:r.abort());g.goto('http://127.0.0.1:8770/test.html')
    for M in 'sargento sensei hippy luna heroe'.split():
        g.goto('http://127.0.0.1:8770/test.html');print(M,g.evaluate("""async m=>{const f=await Fig3D.makeFigure(document.getElementById('c'),m+'.bin',{});let now=0;const rn=performance.now;performance.now=()=>now;const G=['idle','hola','mitad','medalla','fin'],o=[];
         for(const [a,b] of [['idle','hola'],['hola','idle'],['idle','mitad'],['medalla','fin']]){f.set(m+'_'+a);f.render(a==='idle'?0:.3);f.go(m+'_'+b);let q=null,mx=0,ma=0;for(let i=0;i<=24;i++){now+=16.7;f.render(0);const v=['farmL','farmR','handL','handR'].map(n=>[...f.joint(n),...f.quat(n)]);if(q)v.forEach((y,j)=>{const x=q[j];mx=Math.max(mx,Math.hypot(x[0]-y[0],x[1]-y[1],x[2]-y[2])*100);ma=Math.max(ma,2*Math.acos(Math.min(1,Math.abs(x[3]*y[3]+x[4]*y[4]+x[5]*y[5]+x[6]*y[6])))*57.3)});q=v}if(mx>9||ma>26)o.push(a+'>'+b+' '+mx.toFixed(1)+'cm '+ma.toFixed(0)+'°')}performance.now=rn;f.dispose();return o.join('; ')||'transiciones ok'}""",M))
    b.close()
