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
    ims=[];g.evaluate("window.__q=[];const _b=playNext;S.work=30;MY.push({id:'zz',name:'x',desc:'',ex:[...ONESIDE],mine:true});S.routine='zz'")
    g.evaluate("window.__src=[];new MutationObserver(m=>m.forEach(x=>window.__src.push(voiceEl.src))).observe(voiceEl,{attributes:true,attributeFilter:['src']})")
    g.evaluate("document.getElementById('go').click()");g.wait_for_timeout(300);g.evaluate("clearInterval(tick);window.__t=.3;F3.phase=()=>window.__t")
    ks=g.evaluate("plan.map((x,i)=>x.t==='work'?[i,x.e]:null).filter(Boolean)")
    for i,k in ks:
        g.evaluate("i=>{enter(i,false)}",i);g.wait_for_timeout(350);g.screenshot(path='/tmp/q.png');ims.append(Image.open('/tmp/q.png').convert('RGB').crop((0,80,390,520)))
        g.evaluate("()=>{for(let j=0;j<15;j++)step()}");g.wait_for_timeout(900);g.screenshot(path='/tmp/q.png');ims.append(Image.open('/tmp/q.png').convert('RGB').crop((0,80,390,520)))
    print('voz',g.evaluate("[...new Set(window.__src)].map(x=>x.split('/').slice(-2).join('/'))"))
    print('lado al pasar',g.evaluate("(enter(2,false),document.getElementById('fig').style.transform)"))
    o=Image.new('RGB',(390*8,440*2))
    for n,m in enumerate(ims):o.paste(m,(n%8*390,n//8*440))
    o.resize((1560,440)).save('/tmp/flip.png');b.close()
