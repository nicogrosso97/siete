import sys,base64,io
from playwright.sync_api import sync_playwright
import http.server,threading,functools
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/siete3d')
class Q(http.server.ThreadingHTTPServer):pass
H.log_message=lambda *a:None
http.server.SimpleHTTPRequestHandler.log_message=lambda *a:None
s=Q(('127.0.0.1',8765),H);threading.Thread(target=s.serve_forever,daemon=True).start()
shots=eval(sys.argv[1])
COL=int(sys.argv[2]) if len(sys.argv)>2 else 4
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    g=b.new_page();g.on('console',lambda m:print(m.text) if m.type=='error' else 0);g.on('pageerror',lambda e:print('ERR',e))
    g.goto('http://127.0.0.1:8765/test.html')
    g.evaluate(("async()=>{window.f=await Fig3D.makeFigure(document.getElementById('c'),'male.bin',{keep:true})}").replace('male.bin',__import__('os').environ.get('M','male')+'.bin'))
    ims=[]
    for hs,k,t,sp,*z in shots:
        g.evaluate('h=>f.hair(h)',hs)
        u=g.evaluate("([k,t,s,z])=>{f.set(k);f.close(z[0]==='cara');f.shot(0,0);if(z[0]==='zoom'){f.shot(z[1],z[2]);z=[]}f.talk(z[0]==='cara'?z[1]:0);if(z[0]==='cara')z=[];if(z.length)f.cam(z[0],z[1]);f.spin(s);f.render(t);return document.getElementById('c').toDataURL('image/png')}",[k,t,sp,z])
        im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA');w=Image.new('RGBA',im.size,'white');w.alpha_composite(im);ims.append(w.convert('RGB'))
    r=g.evaluate("()=>{f.set('squat');let o=[],a=null;for(let i=0;i<=60;i++){f.render(i/60);const b=[...f.joint('farmL'),...f.joint('fingL')];if(a){o.push(Math.hypot(b[0]-a[0],b[1]-a[1],b[2]-a[2]),Math.hypot(b[3]-a[3],b[4]-a[4],b[5]-a[5]))}a=b}return [Math.max(...o),o.reduce((x,y)=>x+y)/o.length]}");print('salto max/medio',r)
    n=min(COL,len(ims));W,Hh=ims[0].size;o=Image.new('RGB',(W*n,Hh*((len(ims)+n-1)//n)),'white')
    for i,m in enumerate(ims):o.paste(m,(i%n*W,i//n*Hh))
    o.save('/tmp/shot.png');b.close()
