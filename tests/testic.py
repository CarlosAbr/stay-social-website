import os
from playwright.sync_api import sync_playwright
from PIL import Image
import io
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':1440,'height':900},device_scale_factor=2); g.goto('file://'+os.getcwd()+'/docs/index.html'); g.wait_for_timeout(600)
    S=['.i360','.idig','.t-llave','.t-cama','.t-cabana','.t-edificio','.t-plataforma','.t-app']; o=Image.new('RGB',(6*200,len(S)*200),'#fff')
    for c in range(6):
        g.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={c}*750+200}})")
        for r,s in enumerate(S):
            e=g.locator(s).first; i=Image.open(io.BytesIO(e.screenshot())).resize((180,180)); o.paste(i,(c*200,r*200))
    o.save('capturas/ic.png')
    g.evaluate("document.getAnimations().forEach(a=>a.play())"); g.locator('.duo').scroll_into_view_if_needed(); g.wait_for_timeout(900); g.locator('.duo').screenshot(path='capturas/duo.png')
    g.emulate_media(reduced_motion='reduce'); g.wait_for_timeout(200); print('reduce', g.evaluate("document.getAnimations().filter(a=>a.playState=='running').length"))
