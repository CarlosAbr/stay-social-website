import threading,http.server,functools,sys
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8124),functools.partial(H,directory='docs')); threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for f,w in(('sequire',1440),('sequire-en',390),('everbetterme',1440),('everbetterme-en',390),('index',1440),('index',390),('en',1000),('everbetterme',1000),('sequire',1000)):
        g=b.new_page(viewport={'width':w,'height':900}); er=[]
        g.on('pageerror',lambda e:er.append(str(e))); g.on('response',lambda r:r.status>=400 and er.append(r.url))
        g.goto(f'http://127.0.0.1:8124/{f}.html'); H_=g.evaluate('document.body.scrollHeight')
        for y in range(0,H_+1500,600): g.evaluate(f'scrollTo({{top:{y},behavior:"instant"}})'); g.wait_for_timeout(90)
        g.wait_for_timeout(500); r={}
        q=lambda s:g.locator(s)
        D=lambda k:f'[data-dm={k}] '
        if f.startswith('sequire') and w!=1000:
            q(D('cover')+'.sw').click(); r['dark']=q(D('cover')+'.win.dk').count()
            q(D('cover')+'.tops button').nth(0).click(); r['top10']=q(D('cover')+'.topt tr').count()
            q(D('know')+'.mvs button').nth(1).click(); r['buyers']=q(D('know')+'.mvt tr td').first.inner_text()
            q(D('kit')+'.kits button').nth(1).click(); r['kit']=q(D('kit')+'.win.dk').count()
            q(D('iter')+'.its button').nth(1).click(); r['iter']=q(D('iter')+'.old').count()
            B=D('board'); q(B+'.edb').click(); q(B+'[data-k=part] [data-a=x]').click(); r['mods']=q(B+'.md2').count(); q(B+'[data-add=own]').click(); q(B+'[data-k=own] [data-a=l]').click(); q(B+'[data-k=hold] [data-a=w]').click()
            if w>1000:
                q(B+'.wbar').scroll_into_view_if_needed(); g.wait_for_timeout(500); a=q(B+'[data-k=hold]').bounding_box(); o0=[x.get_attribute('data-k') for x in q(B+'.md2').all()]; t=q(B+'[data-k=range]').bounding_box()
                g.mouse.move(a['x']+90,a['y']+90); g.mouse.down(); g.mouse.move(t['x']+80,t['y']+80,steps=12); g.wait_for_timeout(400); g.mouse.move(t['x']+90,t['y']+85,steps=5); g.mouse.up(); r['drag']=(o0,[x.get_attribute('data-k') for x in q(B+'.md2').all()])
            q(D('scale')+'.i1').fill('1000000'); r['deal']=q(D('scale')+'.v3').inner_text(); q(D('scale')+'.scs button').nth(1).click()
            for k in(0,2,4): q(D('scale')+f'[data-s="{k}"]').click()
            r['again']=q(D('scale')+'.again').count()
        if f.startswith('ever') and w!=1000:
            for k in('actividad','voz'):
                for _ in range(2): q(D(k)+'.nx').click(); g.wait_for_timeout(700)
                r[k]=q(D(k)+'.cnt').inner_text()
            for i in range(3): q(D('modos')+'[data-m]').nth(i).click()
            r['modos']=q(D('modos')+'.ui').get_attribute('class'); q(D('familia')+'label').nth(1).click(); r['fam']=q(D('familia')+'.cnt').inner_text()
            for dm in('app','tienda'):
                n=q(D(dm)+'.x-tabs button').count()
                for i in range(n):
                    q(D(dm)+'.x-tabs button').nth(i).click(); g.wait_for_timeout(500); c=0
                    while c<12:
                        h=q(D(dm)+'.x-in .hot')
                        if q(D(dm)+'.pad:not(.ok)').count(): q(D(dm)+'.pad').press('Enter'); g.wait_for_timeout(1700); continue
                        if not h.count() or q(D(dm)+'.x-dev.desk').count(): break
                        h.first.evaluate('e=>e.click()'); g.wait_for_timeout(250); c+=1
                    r[f'{dm}{i}']=c
            q(D('app')+'.x-tabs button').nth(0).click(); q(D('tienda')+'.x-tabs button').nth(0).click()
        if f in('index','en'):
            q(D('know')+'.mvs button').nth(1).click(); q(D('voz')+'.phone').click(); g.wait_for_timeout(700); r['home']=(q(D('voz')+'.cnt').inner_text(),g.url[-10:])
        g.wait_for_timeout(1200)
        print(f,w,r,'ovf',g.evaluate('document.documentElement.scrollWidth-innerWidth'),er)
        g.evaluate('scrollTo({top:0,behavior:"instant"})'); g.add_style_tag(content='.bar{display:none!important}header{position:static!important}.how .tx{position:static!important}')
        g.screenshot(path=f'capturas/d-{f}-{w}.png',full_page=True)
