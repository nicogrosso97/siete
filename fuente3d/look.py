import sys,base64,io,http.server,threading,functools,os
from playwright.sync_api import sync_playwright
from PIL import Image
http.server.SimpleHTTPRequestHandler.log_message=lambda *a:None
s=http.server.ThreadingHTTPServer(('127.0.0.1',8771),functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/siete3d'));threading.Thread(target=s.serve_forever,daemon=True).start()
shots=eval(sys.argv[1]);COL=int(sys.argv[2]) if len(sys.argv)>2 else 6
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);ims=[]
    for sx in('male','female'):
        L=[x for x in shots if x[0]==sx]
        if not L:continue
        g=b.new_page();g.on('console',lambda m:print(m.text[:900]) if m.type=='error' else 0);g.on('pageerror',lambda e:print('ERR',e));g.route('**/fonts.g*/**',lambda r:r.abort());g.goto('http://127.0.0.1:8771/test.html')
        g.evaluate("async m=>{window.f=await Fig3D.makeFigure(document.getElementById('c'),m+'.bin',{keep:true})}",sx)
        for _,hair,pat,wear,mv,t,sp,y,d in L:
            u=g.evaluate("([h,p,w,m,t,s,y,d])=>{f.hair(h);f.pattern(p);f.wear(w);f.set(m);f.shot(y,d);f.spin(s-f.info(m).view[0]);f.render(t);return document.getElementById('c').toDataURL('image/png')}",[hair,pat,wear,mv,t,sp,y,d])
            im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA');w=Image.new('RGBA',im.size,'#dfe6ee');w.alpha_composite(im);ims.append(w.convert('RGB'))
    n=min(COL,len(ims));W,H=ims[0].size;o=Image.new('RGB',(W*n,H*((len(ims)+n-1)//n)),'white')
    for i,m in enumerate(ims):o.paste(m,(i%n*W,i//n*H))
    o.resize((o.width*2//3,o.height*2//3)).save('/tmp/look.png');b.close()
