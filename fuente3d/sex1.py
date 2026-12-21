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
    L=lambda:g.wait_for_function("f3state==='listo'",timeout=60000)
    g.evaluate("document.getElementById('pj').scrollIntoView()");g.click('[data-x=f]');L();g.wait_for_timeout(1500);g.screenshot(path='/tmp/x0.png')
    print('peinados',g.evaluate("F3.styles()"),g.evaluate("JSON.stringify(PJ)"),g.evaluate("document.querySelectorAll('canvas').length"))
    g.click('[data-h=melena]');g.click('[data-p=hairC][data-c="#b98a4a"]');g.click('[data-p=shirt][data-c="#2b62d9"]');g.wait_for_timeout(700);g.screenshot(path='/tmp/x1.png')
    g.evaluate("document.getElementById('exs').scrollIntoView()");g.wait_for_timeout(900);g.screenshot(path='/tmp/x2.png')
    # cambios rápidos seguidos
    g.evaluate("for(const x of ['m','f','m','f'])document.querySelector('[data-x='+x+']').click()");L();g.wait_for_timeout(400);print('tras cambios rapidos',g.evaluate("[PJ.sex,F3.styles()[0],document.querySelectorAll('canvas').length]"))
    g.evaluate("document.getElementById('go').click()");g.wait_for_timeout(400);g.evaluate("clearInterval(tick);enter(1,false)");g.wait_for_timeout(700);g.screenshot(path='/tmp/x3.png')
    g.evaluate("stopRun();show('home');document.getElementById('pj').scrollIntoView();document.querySelector('[data-x=m]').click()");L();g.wait_for_timeout(1200);print('hombre',g.evaluate("[PJ.sex,F3.styles()[0]]"))
    o=Image.new('RGB',(390*4,844))
    for n in range(4):o.paste(Image.open(f'/tmp/x{n}.png').convert('RGB'),(390*n,0))
    o.save('/tmp/sex.png');b.close()
