import threading,http.server,functools
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8136),functools.partial(H,directory='prueba')); threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for f,w,h in(('index',1440,900),('en',1000,800),('index',390,844)):
        g=b.new_page(viewport={'width':w,'height':h},has_touch=w<500); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto(f'http://127.0.0.1:8136/{f}.html')
        for k in('mas-recorridos','mas-productos'):
            B=g.locator(f'[data-hoja={k}]'); B.evaluate('e=>e.scrollIntoView({block:"center",behavior:"instant"})'); g.wait_for_timeout(1500); B.evaluate('e=>e.scrollIntoView({block:"center",behavior:"instant"})'); g.wait_for_timeout(500); x0=B.bounding_box()['x']; y0=g.evaluate('scrollY'); B.click(); g.wait_for_timeout(800); D=g.locator('#'+k)
            S=lambda n:g.screenshot(path=f'capturas/h-{k}-{f}-{w}-{n}.png')
            S(1); top=lambda:round(D.locator('.panel').bounding_box()['y']); a=top(); g.mouse.move(w/2,h*.7); g.mouse.wheel(0,h*.4); g.wait_for_timeout(500); fija=D.evaluate('e=>e.classList.contains("fija")'); g.mouse.wheel(0,500); g.wait_for_timeout(500); S(2); tapa=round(D.locator('.tapa').bounding_box()['y'])
            r=['dx',B.bounding_box()['x']-x0,a,fija,'tapa',tapa]
            g.keyboard.press('Escape'); g.wait_for_timeout(450); r.append(('esc',D.evaluate('e=>e.open'),g.evaluate('scrollY')==y0,g.evaluate('document.activeElement.dataset.hoja')==k))
            B.click(); g.wait_for_timeout(700); g.mouse.click(w/2,40); g.wait_for_timeout(450); r.append(('fondo',D.evaluate('e=>e.open')))
            B.click(); g.wait_for_timeout(700); g.mouse.move(w/2,h*.7); g.mouse.wheel(0,-h*.4); g.wait_for_timeout(900); r.append(('bajar',D.evaluate('e=>e.open')))
            B.click(); g.wait_for_timeout(700); g.mouse.wheel(0,-h*.1); g.wait_for_timeout(900); r.append(('rebota',top()==a)); D.locator('.cerrar').click(); g.wait_for_timeout(450); r.append(('x',D.evaluate('e=>e.open')))
            print(f,w,k,r,'ovf',g.evaluate('document.documentElement.scrollWidth-innerWidth'),er)
