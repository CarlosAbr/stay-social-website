import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in((1440,900),(1024,768),(390,844),(360,640)):
        for f in('index','en'):
            g=b.new_page(viewport={'width':w,'height':h}); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto('file://'+os.getcwd()+f'/docs/{f}.html'); g.wait_for_timeout(1100)
            cta=g.locator('.hero summary').bounding_box(); g.click('.hero summary'); g.wait_for_timeout(200)
            box=[a.bounding_box() for a in g.locator('.hero .wa ul a').all()]
            if f=='index': g.screenshot(path=f'capturas/menu-{w}.png')
            g.keyboard.press('Escape'); closed=g.evaluate("!document.querySelector('.hero details').open")
            small=g.evaluate("[...document.querySelectorAll('a,summary')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height&&(r.height<40)&&!e.classList.contains('skip')}).map(e=>e.textContent.trim().slice(0,20)+' '+Math.round(e.getBoundingClientRect().height))")
            print(w,f,'cta',{k:round(v) for k,v in cta.items()},'links',[[round(x[k]) for k in('x','y','width','height')] for x in box],'esc',closed,'ovf',g.evaluate('document.documentElement.scrollWidth-innerWidth'),small,er)
            if w==390 and f=='index':
                g.evaluate("scrollTo(0,1500)"); g.wait_for_timeout(700); g.click('.bar summary'); g.wait_for_timeout(300); g.screenshot(path='capturas/bar.png')
    g=b.new_page(viewport={'width':1024,'height':768}); g.goto('file://'+os.getcwd()+'/docs/index.html'); g.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); g.wait_for_timeout(900); g.screenshot(path='capturas/tablet.png',full_page=True)
