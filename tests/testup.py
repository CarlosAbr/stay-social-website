import threading,http.server,functools
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8133),functools.partial(H,directory='docs')); threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for f,w in(('index',1440),('index',1920),('index',1200),('index',390),('everbetterme-en',1440),('sequire',390)):
        g=b.new_page(viewport={'width':w,'height':850}); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto(f'http://127.0.0.1:8133/{f}.html'); g.wait_for_timeout(500)
        if f=='index': g.screenshot(path=f'capturas/u-top-{w}.png')
        v0=g.locator('.subir').is_visible(); g.evaluate('scrollTo({top:2200,behavior:"instant"})'); g.wait_for_timeout(600); g.screenshot(path=f'capturas/u-mid-{f}-{w}.png'); v1=g.locator('.subir').is_visible()
        g.evaluate('scrollTo({top:99999,behavior:"instant"})'); g.wait_for_timeout(700); g.screenshot(path=f'capturas/u-end-{f}-{w}.png'); g.locator('.subir').click(); g.wait_for_timeout(1800)
        print(f,w,v0,v1,'y',g.evaluate('scrollY'),g.evaluate('document.activeElement.className'),'ovf',g.evaluate('document.documentElement.scrollWidth-innerWidth'),er)
