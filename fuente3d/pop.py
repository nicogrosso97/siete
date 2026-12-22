import sys,json,http.server,threading,functools
from playwright.sync_api import sync_playwright
http.server.SimpleHTTPRequestHandler.log_message=lambda *a:None
s=http.server.ThreadingHTTPServer(('127.0.0.1',8769),functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/siete3d'));threading.Thread(target=s.serve_forever,daemon=True).start()
M=sys.argv[1];mv=sys.argv[2].split(',')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page()
    g.route('**/fonts.g*/**',lambda r:r.abort());g.goto('http://127.0.0.1:8769/test.html')
    g.evaluate("async m=>{window.f=await Fig3D.makeFigure(document.getElementById('c'),m+'.bin',{keep:true})}",M)
    for k in mv:
        r=g.evaluate("""k=>{f.set(k);const N=240,J=['uarmL','uarmR','farmL','farmR','handL','handR','fingL','fingR','shinL','shinR','footL','footR','toeL','toeR','hips','head'],o={};let a=null;
          for(let i=0;i<=N;i++){f.pose?f.pose(i/N):f.render(i/N);const b=J.map(n=>[...f.joint(n),...(f.quat?f.quat(n):[0,0,0,1])]);if(a)J.forEach((n,j)=>{const x=a[j],y=b[j],d=Math.hypot(x[0]-y[0],x[1]-y[1],x[2]-y[2])*1000,q=2*Math.acos(Math.min(1,Math.abs(x[3]*y[3]+x[4]*y[4]+x[5]*y[5]+x[6]*y[6])))*57.3;(o[n]=o[n]||[]).push([i/N,d,q])});a=b}
          return Object.fromEntries(Object.entries(o).map(([n,v])=>{const D=[...v].sort((x,y)=>y[1]-x[1])[0],R=[...v].sort((x,y)=>y[2]-x[2])[0];return [n,[D[1].toFixed(0)+'mm@'+D[0].toFixed(2),R[2].toFixed(1)+'°@'+R[0].toFixed(2)]]}))}""",k)
        print(k,json.dumps(r,ensure_ascii=False))
    b.close()
