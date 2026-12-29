import os
from playwright.sync_api import sync_playwright
Q="(()=>{const v=document.querySelector('video');return [+v.currentTime.toFixed(1),'dur',+v.duration.toFixed(1),'pausa',v.paused,'mudo',v.muted,'ctl',v.controls,document.querySelector('.pause').getAttribute('aria-label'),'ovf',document.documentElement.scrollWidth-innerWidth]})()"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in((1440,900),(390,844)):
        g=b.new_page(viewport={'width':w,'height':h}); g.goto('file://'+os.getcwd()+'/docs/index.html'); g.wait_for_timeout(500); print(w,'inicio',g.evaluate(Q))
        g.evaluate("document.documentElement.style.scrollBehavior='auto';document.querySelector('#nosotros p').scrollIntoView()"); g.wait_for_timeout(1800); print('visible',g.evaluate(Q)); g.screenshot(path=f'capturas/video-{w}.png')
        g.click('.pause'); g.wait_for_timeout(200); print('pausa',g.evaluate(Q)); g.click('.play'); g.wait_for_timeout(700); print('sonido',g.evaluate(Q))
        g.evaluate("document.querySelector('video').currentTime=99"); g.wait_for_timeout(900); print('fin',g.evaluate(Q))
