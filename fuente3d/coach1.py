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
    sh=lambda n:(g.wait_for_timeout(900),g.screenshot(path=f'/tmp/x{n}.png'))
    print('sin coach 3D',g.evaluate("[coach().id,hasC(),!!document.getElementById('ch3')]"))
    g.evaluate("document.querySelector('[data-co=sargento]').click()");g.wait_for_function("CF!==null",timeout=40000);g.evaluate("document.getElementById('ch3').scrollIntoView({block:'center'})");g.wait_for_timeout(2600);g.screenshot(path='/tmp/x0.png')
    g.evaluate("window.__v=[];voiceEl.play=()=>{window.__v.push(voiceEl.src.split('/').pop());setTimeout(()=>voiceEl.dispatchEvent(new Event('ended')),30);return Promise.resolve()}")
    g.evaluate("document.getElementById('go').click()");g.evaluate("clearInterval(tick)");g.wait_for_timeout(1500);g.screenshot(path='/tmp/x1.png');print('inicio',g.evaluate("[cG,left,cUntil,document.getElementById('runC').hidden]"))
    g.evaluate("for(let i=0;i<7;i++)step()");sh(2);print('despues',g.evaluate("[left,document.getElementById('runC').hidden,document.getElementById('run3').style.opacity]"))
    m=g.evaluate("plan.findIndex((p,i)=>isMid(i))");print('mitad en',m,g.evaluate("plan.length"),g.evaluate("plan.filter((p,i)=>isMid(i)).length"));g.evaluate("m=>{window.__v=[];enter(m)}",m);g.wait_for_timeout(1300);g.screenshot(path='/tmp/x3.png');print(g.evaluate("[cG,window.__v,left,cUntil]"))
    g.evaluate("for(let i=0;i<7;i++)step()");g.wait_for_timeout(300);print('descanso, muneco',g.evaluate("document.getElementById('runC').hidden"))
    g.evaluate("enter(1,false);moved=0;let n=0;while(document.getElementById('done').hidden&&n++<5000)step()");g.wait_for_timeout(2500);g.screenshot(path='/tmp/x4.png');print('fin',g.evaluate("[cG,window.__v.slice(-2)]"))
    g.evaluate("H=H.concat([1,2,3,4,5].map(()=>({...H[0]})));save('hist',H)");g.click('#back');g.wait_for_timeout(300);g.evaluate("document.getElementById('go').click()");g.evaluate("clearInterval(tick);n=0;while(document.getElementById('done').hidden&&n++<5000)step()");g.wait_for_timeout(1500);g.screenshot(path='/tmp/x5.png');print('sin medalla',g.evaluate("[cG,cfCv.parentNode.id]"))
    g.click('#back');g.evaluate("document.querySelector('[data-co=luna]').click()");g.wait_for_timeout(400);g.evaluate("document.getElementById('go').click()");g.wait_for_timeout(300);print('Luna',g.evaluate("[hasC(),document.getElementById('runC').hidden,document.getElementById('run3').hidden]"))
    o=Image.new('RGB',(390*6,844))
    for n in range(6):o.paste(Image.open(f'/tmp/x{n}.png').convert('RGB'),(390*n,0))
    o.save('/tmp/coach.png');b.close()
