import threading,http.server,functools,io
from playwright.sync_api import sync_playwright
from PIL import Image
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8126),functools.partial(H,directory='docs')); threading.Thread(target=sv.serve_forever,daemon=True).start()
# Congela la transición de llegada en varios momentos
HOOK="""addEventListener('pagereveal',e=>{window.__vt=!!e.viewTransition;const v=e.viewTransition;if(!v)return;v.ready.then(()=>{window.__a=document.getAnimations().filter(a=>a.effect.pseudoElement?.startsWith('::view-transition'));__a.forEach(a=>a.pause());window.__n=[...new Set(__a.map(a=>a.effect.pseudoElement))].filter(x=>x.includes('group')).join()}).catch(x=>window.__n='ERR '+x)})"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in((1440,900),(390,844)):
        c=b.new_context(viewport={'width':w,'height':h}); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.add_init_script(HOOK)
        g.goto('http://127.0.0.1:8126/index.html'); g.wait_for_timeout(800)
        def shot(tag,T=(0,120,240,360,480,620)):
            g.wait_for_timeout(900); print(w,tag,g.url[22:],g.evaluate('[window.__vt,window.__n,document.documentElement.className]'),er)
            if not g.evaluate('!!window.__a'): return
            o=Image.new('RGB',(len(T)*(w//2+8),h//2),'#c33')
            for i,t in enumerate(T):
                g.evaluate(f'__a.forEach(a=>a.currentTime={t})'); g.wait_for_timeout(60)
                o.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((w//2,h//2)),(i*(w//2+8),0))
            o.save(f'capturas/vt-{tag}-{w}.png'); g.evaluate('__a.forEach(a=>a.finish())'); g.wait_for_timeout(300)
        for n,k in((2,'ebm'),(1,'seq')):
            g.evaluate(f"document.querySelector('.duo>li:nth-child({n})').scrollIntoView({{block:'start',behavior:'instant'}});scrollBy({{top:-90,behavior:'instant'}})"); g.wait_for_timeout(900)
            g.locator(f'.duo>li:nth-child({n}) h3 a').click(position={'x':20,'y':10}); shot(k)
            if k=='ebm': g.locator('.back').click(); shot('regreso')
        g.locator('.nxt a').scroll_into_view_if_needed(); g.wait_for_timeout(400); g.locator('.nxt a').click(); shot('siguiente')
        g.go_back(); shot('atras')
