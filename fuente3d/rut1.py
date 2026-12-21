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
    r=g.evaluate("""()=>{const bad=[],out=[];for(const x of RT){for(const k of x.ex)if(!EX[k])bad.push(x.id+':'+k);out.push([x.name,LV[x.lv],fmt(totalSec(x)),x.ex.length+'x'+T(x).rounds,quiet(x)?'sin saltos':'',chair(x)?'silla':''].join(' | '))}return {bad,out,dup:RT.length-new Set(RT.map(x=>x.id)).size}}""")
    print('MAL',r['bad'],r['dup']);print('\n'.join(r['out']))
    g.wait_for_timeout(500);g.screenshot(path='/tmp/x0.png');g.evaluate("document.getElementById('fLv').scrollIntoView()");g.wait_for_timeout(900);g.screenshot(path='/tmp/x1.png')
    g.click('[data-l="3"]');g.click('[data-g=quemar]');g.wait_for_timeout(700);g.screenshot(path='/tmp/x2.png');g.click('[data-r=tabata]');g.wait_for_timeout(900);g.screenshot(path='/tmp/x3.png')
    print('tabata',g.evaluate("(build(),[plan.length,plan.filter(p=>p.t==='work').length,plan[1].s,plan[2].s])"))
    g.evaluate("document.querySelector('[data-k=work][data-d=\"5\"]').click()");print('tras +5',g.evaluate("[JSON.stringify(T(rt())),S.work,!!document.getElementById('tmR')]"))
    g.evaluate("document.getElementById('settings').scrollIntoView()");g.wait_for_timeout(300);g.screenshot(path='/tmp/x4.png');g.click('#tmR');print('recomendado',g.evaluate("JSON.stringify(T(rt()))"))
    print('combinaciones vacias',g.evaluate("(()=>{const o=[];for(const l of [1,2,3])for(const [q,n] of GOALS)if(!ALL().some(x=>x.lv===l&&(q==='silencio'?quiet(x):x.g.includes(q))))o.push(LV[l]+'+'+n);return o})()"))
    o=Image.new('RGB',(390*5,844))
    for n in range(5):o.paste(Image.open(f'/tmp/x{n}.png').convert('RGB'),(390*n,0))
    o.save('/tmp/rut.png');b.close()
