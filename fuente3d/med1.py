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
    sh=lambda n:(g.wait_for_timeout(700),g.screenshot(path=f'/tmp/x{n}.png'))
    print('vacio',g.evaluate("medals([]).filter(m=>m.day).length"));g.evaluate("document.getElementById('recs').scrollIntoView()");sh(0)
    # historial de prueba: 6 dias seguidos hasta ayer, hueco de 10 dias antes
    g.evaluate("""()=>{const mk=(back,r,sec,hr,c)=>{const d=new Date();d.setDate(d.getDate()-back);d.setHours(hr,0,0,0);return {day:dkey(d),at:+d,r,sec,c}};H=[mk(20,'clasico',470,18),mk(6,'primer',300,7,'luna'),mk(5,'tabata',470,23,'sargento'),mk(4,'clasico',470,19,'luna'),mk(3,'fuego',1185,19,'hippy'),mk(2,'quema',940,19,'sensei'),mk(1,'abdomen',585,19,'heroe')];save('hist',H);renderHome()}""")
    print('racha',g.evaluate("[streak(),facts(H).at(-1)]"));print('ganadas',g.evaluate("medals(H).filter(m=>m.day).map(m=>m.n+' '+m.day)"))
    g.evaluate("document.getElementById('recs').scrollIntoView()");sh(1);g.click('#moreM');sh(2);g.click('#med [data-m]');sh(3);g.click('#mdX')
    # termina salteando todo: no cuenta
    g.evaluate("document.getElementById('go').click()");g.evaluate("clearInterval(tick);while(document.getElementById('done').hidden)document.getElementById('skip').click()");print('salteada',g.evaluate("[H.length,document.getElementById('doneTxt').textContent]"));g.click('#back')
    # termina de verdad
    g.evaluate("window.__v=[];const o=voiceEl.play.bind(voiceEl);voiceEl.play=()=>{window.__v.push(voiceEl.src.split('/').pop());setTimeout(()=>voiceEl.dispatchEvent(new Event('ended')),30);return Promise.resolve()}")
    g.evaluate("document.getElementById('go').click()");g.evaluate("clearInterval(tick);let n=0;while(document.getElementById('done').hidden&&n++<5000)step()");g.wait_for_timeout(600);print('completa',g.evaluate("[H.length,H.at(-1).sec,H.at(-1).c,document.getElementById('doneH').textContent,document.getElementById('doneTxt').textContent,window.__v.slice(-2)]"));sh(4)
    o=Image.new('RGB',(390*5,844))
    for n in range(5):o.paste(Image.open(f'/tmp/x{n}.png').convert('RGB'),(390*n,0))
    o.save('/tmp/med.png');b.close()
