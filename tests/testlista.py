import threading,http.server,functools,re,os
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8135),functools.partial(H,directory='docs')); threading.Thread(target=sv.serve_forever,daemon=True).start()
for f in sorted(os.listdir('docs')):
    if f.endswith('.html'):
        s=open('docs/'+f).read(); bad=[u for u in set(re.findall(r'(?:href|src)="([^"#:]+)(?:#[^"]*)?"',s)) if not os.path.exists('docs/'+u)]
        bad+=[u+'#'+h for u,h in re.findall(r'href="([a-z-]+\.html)#([^"]+)"',s) if f'id="{h}"' not in open('docs/'+u).read()]; bad and print('ROTO',f,bad)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w in(1440,1000,390):
        c=b.new_context(viewport={'width':w,'height':900})
        for f in('index','en','recorridos','productos','recorridos-en','productos-en'):
            g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto(f'http://127.0.0.1:8135/{f}.html')
            for y in range(0,5000,500): g.evaluate(f'scrollTo({{top:{y},behavior:"instant"}})'); g.wait_for_timeout(50)
            x=''
            if f=='index':
                for i in range(2):
                    with c.expect_page() as n: g.locator('.mas').nth(i).click()
                    x+=n.value.url[22:]+' '
            if f=='productos':
                g.locator('.duo h3 a').nth(1).click(position={'x':10,'y':8}); g.wait_for_timeout(900); x=g.url[22:]; g.go_back(); g.wait_for_timeout(900)
            print(w,f,x,'tours',g.locator('.tours li').count(),'ovf',g.evaluate('document.documentElement.scrollWidth-innerWidth'),er)
            g.evaluate('scrollTo({top:0,behavior:"instant"})'); g.add_style_tag(content='.bar,.subir{display:none!important}header{position:static!important}'); g.screenshot(path=f'capturas/l-{f}-{w}.png',full_page=True)
