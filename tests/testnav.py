import threading,http.server,functools
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8123),functools.partial(H,directory='site')); threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w in(1440,390):
        g=b.new_page(viewport={'width':w,'height':850}); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
        u=lambda:g.url.split('8123/')[1]
        g.goto('http://127.0.0.1:8123/index.html'); r=[]
        def c(s): g.locator(s).first.click(); g.wait_for_load_state(); g.wait_for_timeout(300); r.append(u())
        c('.duo h3 a'); c('.nxt a'); c('a[href="everbetterme-en.html"]'); c('.back'); c('.duo li:nth-child(2) h3 a'); c('.nxt a')
        print(w,r,'scrollY',g.evaluate('scrollY'),er)
