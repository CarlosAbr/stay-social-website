import threading,http.server,functools
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8137),functools.partial(H,directory='prueba')); threading.Thread(target=sv.serve_forever,daemon=True).start()
# Contraste de todos los textos sobre color plano
C="""()=>{const P=c=>{const m=c.match(/[\\d.]+/g).map(Number);return m.length<4?[...m,1]:m},L=c=>{const f=c.slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]};const out={};
const w=document.createTreeWalker(document.body,4);while(w.nextNode()){const t=w.currentNode,e=t.parentElement;if(!t.data.trim()||!e.offsetParent||e.closest('script,style,.vh,.skip,.phone,.promo,.fr,.off,.ui,button:disabled,.kp'))continue;let b=null,n=e;while(n){const c=P(getComputedStyle(n).backgroundColor);if(c[3]>.9){b=c;break}n=n.parentElement}b=b||[13,13,13];const a=L(P(getComputedStyle(e).color)),d=L(b),r=(Math.max(a,d)+.05)/(Math.min(a,d)+.05),big=parseFloat(getComputedStyle(e).fontSize)>=24;if(r<(big?3:4.5))out[(e.className||e.tagName)+'|'+t.data.trim().slice(0,22)]=+r.toFixed(2)}return out}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w in(1440,390):
        c=b.new_context(viewport={'width':w,'height':900})
        for f in('index','everbetterme','sequire'):
            g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto(f'http://127.0.0.1:8137/{f}.html')
            g.evaluate('localStorage.clear()'); g.reload()
            for m in('oscuro','claro'):
                for y in range(0,g.evaluate('document.body.scrollHeight'),600): g.evaluate(f'scrollTo({{top:{y},behavior:"instant"}})'); g.wait_for_timeout(50)
                g.evaluate('scrollTo({top:0,behavior:"instant"})'); g.wait_for_timeout(500)
                print(f,w,m,g.evaluate('document.documentElement.dataset.tema'),'bajo contraste:',g.evaluate(C),'ovf',g.evaluate('document.documentElement.scrollWidth-innerWidth'),er)
                s=g.add_style_tag(content='.bar,.subir{display:none!important}header{position:static!important}.how .tx{position:static!important}'); g.screenshot(path=f'capturas/t-{f}-{w}-{m}.png',full_page=True); s.evaluate('e=>e.remove()')
                if f=='index' and m=='oscuro' : g.locator('[data-hoja=mas-productos]').click(); g.wait_for_timeout(800); g.screenshot(path=f'capturas/t-hoja-{w}.png'); g.keyboard.press('Escape'); g.wait_for_timeout(400); g.evaluate('scrollTo({top:0,behavior:"instant"})'); g.wait_for_timeout(300)
                if m=='oscuro': g.locator('.tema').click()
            g.reload(); g.wait_for_timeout(200); assert g.evaluate('document.documentElement.dataset.tema')=='claro'
