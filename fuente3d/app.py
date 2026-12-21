from playwright.sync_api import sync_playwright
import http.server,threading,functools,sys
from PIL import Image
http.server.SimpleHTTPRequestHandler.log_message=lambda *a:None
s=http.server.ThreadingHTTPServer(('127.0.0.1',8767),functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/siete-pwa'));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    c=b.new_context(viewport={'width':390,'height':844},service_workers='block');g=c.new_page();g.on('pageerror',lambda e:print('ERR',e))
    g.route('**/fonts.g*/**',lambda r:r.abort())
    def ix(r):
        h=open('/home/claude/siete-pwa/index.html').read().replace('<script>\n{\n','<script>\n',1);k=h.rindex('}\n</script>');h=h[:k]+h[k+1:]
        r.fulfill(body=h,content_type='text/html')
    g.route('**/index.html',ix)
    g.goto('http://127.0.0.1:8767/index.html',wait_until='domcontentloaded');g.wait_for_function("F3!==null",timeout=30000)
    g.evaluate("document.getElementById('exs').scrollIntoView()");g.wait_for_timeout(900);g.screenshot(path='/tmp/home.png')
    g.locator('#pj').scroll_into_view_if_needed();g.evaluate("document.getElementById('pj').scrollIntoView()");g.wait_for_timeout(1200);g.screenshot(path='/tmp/a0.png')
    g.evaluate("document.getElementById('go').click()");g.wait_for_timeout(500)
    ims=[]
    g.evaluate("window.__p=F3.phase;F3.phase=()=>window.__t??0")
    ks=g.evaluate("plan.map((x,i)=>x.t==='work'?[i,x.e]:null).filter(Boolean)")
    T={'jj':1,'wall':0,'push':0,'crunch':1,'stepup':.12,'squat':1,'dips':1,'plank':0,'knees':.25,'lunge':.25,'pushrot':.35,'side':0}
    for i,k in ks:
        g.evaluate("([i,t])=>{window.__t=t;enter(i,false)}",[i,T[k]]);g.wait_for_timeout(500);f=f'/tmp/r_{k}.png';g.screenshot(path=f);ims.append(Image.open(f).convert('RGB'))
    o=Image.new('RGB',(390*4,500*3))
    for n,m in enumerate(ims):o.paste(m.crop((0,60,390,560)),(n%4*390,n//4*500))
    o.save('/tmp/app.png')
    g.set_viewport_size({'width':844,'height':390});g.wait_for_timeout(700);g.screenshot(path='/tmp/land.png')
    ks2=g.evaluate("Object.keys(EX)");ims=[];g.set_viewport_size({'width':390,'height':844})
    for k in "burpee skater tuckjump bridge bulgarian inclinepush pike inchworm bike russian vup sideplankdip birddog reach hamstring cobra".split():
        g.evaluate("k=>{window.__t=F3.info(k).cyc?.3:.8;$('ex').textContent=EX[k][0];$('fig').dataset.k=k;use3D(k)}",k);g.wait_for_timeout(250);f='/tmp/q.png';g.screenshot(path=f);ims.append(Image.open(f).convert('RGB').crop((0,90,390,500)))
    o=Image.new('RGB',(390*4,410*4))
    for n,m in enumerate(ims):o.paste(m,(n%4*390,n//4*410))
    o.save('/tmp/app3.png')
    print('faltan en 3D:',g.evaluate("Object.keys(EX).filter(k=>!Fig3D.has(k))"),'total',len(ks2))
    # ejercicio sin 3D
    print('sin 3D ->' if 0 else 'en 3D ->',g.evaluate("(use3D('burpee'),[document.getElementById('run3').hidden,document.getElementById('fig').style.display])"))
    g.evaluate("stopRun();show('home')");g.wait_for_timeout(500);print('vista previa',g.evaluate("canvas3.parentNode.id"))
    a=Image.open('/tmp/a0.png').convert('RGB');l=Image.open('/tmp/land.png').convert('RGB');z=Image.new('RGB',(390+844,844),'white');z.paste(a,(0,0));z.paste(l,(390,0));z.paste(Image.open('/tmp/r_lunge.png').convert('RGB').resize((210,454)),(420,390));z.save('/tmp/app2.png');b.close()
