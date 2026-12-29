import glob,html,os,json
from PIL import Image,ImageOps
from icons import BIG,SM,TAP
from prueba import L as FICTICIOS,mock
PRUEBA=os.environ.get('PRUEBA'); SALIDA=os.environ.get('SALIDA','docs')
os.makedirs(SALIDA,exist_ok=True)
# Las fotos ya vienen procesadas en docs/img. Los originales (carpeta originales/) solo hacen falta para regenerarlas
def src(h): return glob.glob('originales/*'+h+'*')[0]
def out(h,name,widths,box=None,q=78):
    if os.path.exists(f'docs/img/{name}-{widths[0]}.webp'): return
    im=ImageOps.exif_transpose(Image.open(src(h))).convert('RGB')
    if box: im=im.crop(box)
    for w in widths:
        i=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS) if w<im.width else im
        i.save(f'docs/img/{name}-{w}.webp',quality=q,method=6)
out('601d08c3','torre',[700,1400]); out('cc692f4d','recamara',[700,1400])
full=(0,40,1211,868)
for h,n in dict(c9ba299e='jolla',**{'78608ec6':'metropol','9870a3b7':'moseua','fd8b0a0c':'canada','515bf06e':'agua','b098a286':'dm1','0cf29410':'dm2'}).items(): out(h,n,[600,1211],None,80)
for n in('negro','blanco'):
    im=Image.open(f'assets/img/logo-{n}.png'); im.resize((520,round(im.height*520/im.width)),Image.LANCZOS).save(f'docs/img/logo-{n}.webp',lossless=True)
LH=round(328*520/1844)
SH=1159
C='https://app.cloudpano.com/tours/'
TOURS=[('jolla','La Jolla 106','IVy9tUFHC',('Airbnb','Airbnb'),'w8'),('metropol','Hotel Metropol','nBnvgGvOO',('Hotel','Hotel'),'w4'),
('moseua','Casa Moseua','tDIaW3epy4oOP',('Hotel','Hotel'),'w4'),('canada','Cañada del Sol','ZthRoix_FFK-H',('Cabañas y campamento','Cabins and camping'),'w4'),('agua','Rancho Agua Salada','nCoiXXfbS',('Hotel','Hotel'),'w4'),
('dm1','DM Inmobiliaria',"-W3LjnAHn",('Departamento 1','Apartment 1'),'w5'),('dm2','DM Inmobiliaria','JuwnAhpfd',('Departamento 2','Apartment 2'),'w7')]
S={'es':dict(title='Stay Social | Contenido y productos digitales para negocios',desc='Agencia creativa en Mexicali. Hacemos foto, video, recorridos 360° y redes, y diseñamos sitios web, apps y plataformas.',
skip='Ir al contenido',nav=[('trabajo','Trabajo'),('digital','Productos digitales'),('servicios','Servicios'),('nosotros','Nosotros'),('contacto','Contacto')],
h1='Contenido para que quieran <b>quedarse.</b>',lead='Foto, video, recorridos 360° y redes para hoteles, inmobiliarias y negocios con algo que mostrar.',wa='Escríbenos por WhatsApp',wamsg='Hola, vi su sitio y quiero platicar sobre un proyecto.',
alt='Casa blanca de dos pisos con palmeras, fotografiada al atardecer',
work='Entra a <b>nuestro trabajo.</b>',workp='Siete recorridos 360° que hicimos para nuestros clientes. Elige uno y camínalo.',open='Ver recorrido 360°',newtab='se abre en otra pestaña',
ph=[('torre','Fotografía aérea con dron','Vista aérea de un edificio blanco de departamentos y locales'),('recamara','Fotografía de interiores','Recámara con cama vestida en grises y lámpara encendida')],
serv='Todo tu contenido, <b>un solo equipo.</b>',services=[('Foto y video',['Fotografía lifestyle y arquitectónica','Tomas aéreas con dron','Reels y campañas con guion y talento en cámara','Producción 4K y corrección de color']),('Recorridos 360°',['Matterport y tours personalizados','Integración con Google Street View','Navegación interactiva y etiquetas','Captura HDR en alta resolución']),('Redes y anuncios',['Planeación mensual de contenido','Redacción y publicación','Google Ads','Facebook Ads']),('Web y apps',['Landing pages y sitios web','Sistemas personalizados','Aplicaciones móviles']),('Automatización con AI',['Procesos de tu negocio automatizados con inteligencia artificial'])],
dig='<b>Productos digitales.</b> Plataformas y apps diseñadas por nuestro equipo.',
digi=[('Sequire','Plataforma para empresas que cotizan en bolsa','Ayuda a saber quiénes son los accionistas y a mantenerse en contacto con ellos. La rediseñamos con un sistema de diseño compartido y un tablero que cada persona acomoda a su manera.',None,'Prueba los filtros y el tema oscuro. Usa datos de muestra.'),
('EverBetterMe','App de salud preventiva','Ayuda a las personas mayores a cuidar su salud por su cuenta. Reúne sus datos clínicos, hábitos, metas y planes de cuidado en un solo lugar, y pueden responder con la voz en vez de escribir.',None,'Toca la pantalla para seguir el llenado por voz.')],
about='Somos de Mexicali y nos especializamos en <b>hoteles e inmobiliarias.</b>',aboutp='También trabajamos con negocios de otros giros. Si tienes un espacio, un producto o una historia que mostrar, lo producimos contigo de principio a fin.',
con='Hablemos de tu próximo proyecto.',waT='WhatsApp',mail='Correo',soc='Redes',other='English',ol='en',ohref='en.html',place='Mexicali, Baja California, México'),
'en':dict(title='Stay Social | Content and digital products for businesses',desc='Creative agency in Mexicali, Mexico. We make photos, videos, 360° tours and social media, and design websites, apps and platforms.',
skip='Skip to content',nav=[('trabajo','Work'),('digital','Digital products'),('servicios','Services'),('nosotros','About'),('contacto','Contact')],
h1='Content that makes people want to <b>stay.</b>',lead='Photo, video, 360° tours and social media for hotels, real estate and businesses with something to show.',wa='Message us on WhatsApp',wamsg='Hi, I saw your website and would like to talk about a project.',
alt='White two-story house with palm trees, photographed at sunset',
work='Step inside <b>our work.</b>',workp='Seven 360° tours we made for our clients. Pick one and walk through it.',open='View 360° tour',newtab='opens in a new tab',
ph=[('torre','Aerial drone photography','Aerial view of a white building with apartments and shops'),('recamara','Interior photography','Bedroom with gray bedding and a lit lamp')],
serv='All your content, <b>one team.</b>',services=[('Photo and video',['Lifestyle and architectural photography','Aerial drone shots','Reels and campaigns with scripts and on-camera talent','4K production and color grading']),('360° tours',['Matterport and custom tours','Google Street View integration','Interactive navigation and labels','High-resolution HDR capture']),('Social and ads',['Monthly content planning','Copywriting and publishing','Google Ads','Facebook Ads']),('Web and apps',['Landing pages and websites','Custom systems','Mobile apps']),('AI automation',['Your business processes, automated with AI'])],
dig='<b>Digital products.</b> Platforms and apps designed by our team.',
digi=[('Sequire','Platform for public companies','It helps companies see who their shareholders are and stay in touch with them. We redesigned it with a shared design system and a dashboard each person can arrange their own way.',None,'Try the filters and the dark theme. It uses sample data.'),
('EverBetterMe','Preventive health app','It helps older adults look after their health on their own. Clinical data, habits, goals and care plans are in one place, and people can answer by voice instead of typing.',None,'Tap the screen to follow the voice input.')],
about='We are based in Mexicali and specialize in <b>hotels and real estate.</b>',aboutp='We also work with other kinds of businesses. If you have a space, a product or a story to show, we produce it with you from start to finish.',
con='Let’s talk about your next project.',waT='WhatsApp',mail='Email',soc='Social',other='Español',ol='es',ohref='index.html',place='Mexicali, Baja California, Mexico')}
from urllib.parse import quote
NUM=[('526645615863','+52 664 561 5863'),('526863477458','+52 686 347 7458')]
def was(t,cls=''): 
    m=quote(t['wamsg']); return f'<ul class="{cls}">'+''.join(f'<li><a href="https://wa.me/{n}?text={m}" target="_blank" rel="noopener">{d}</a></li>' for n,d in NUM)+'</ul>'
def wab(t,cls): return f'<details class="wa {cls}"><summary>{t["wa"]}</summary>{was(t)}</details>'
def img(n,ws,alt,sizes,w,h,x='loading="lazy"'): return f'<img src="img/{n}-{ws[0]}.webp" srcset="'+', '.join(f'img/{n}-{i}.webp {i}w' for i in ws)+f'" sizes="{sizes}" width="{w}" height="{h}" alt="{html.escape(alt)}" {x}>'
# Recorridos que se ven en la portada; el resto sale en la hoja inferior
PORTADA=('moseua','canada')
TY=dict(Airbnb='llave',Hotel='cama',Cabañas='cabana',Departamento='edificio')
X={'es':dict(up='Volver arriba',claro='Cambiar a modo claro',oscuro='Cambiar a modo oscuro',h1='<b>Hacemos que tu negocio se antoje.</b> Con foto, video, recorridos 360°, sitios web y apps.',see='Ver recorridos',names='Clientes',
work='<b>Entra a nuestro trabajo.</b> Recorridos 360° que hicimos para nuestros clientes.',ver='Ver {n} {q} más',q={'mas-recorridos':'recorridos','mas-productos':'proyectos'},cerrar='Cerrar',ej='Ejemplo',lt='<b>Más recorridos 360°</b>',ld='<b>Más productos digitales</b>',
serv='<b>Todo tu contenido, un solo equipo.</b> Del guion a la publicación y del sitio web a los anuncios.',
cards=[('Recorridos 360°','Matterport y tours personalizados, Google Street View, etiquetas interactivas y captura HDR.'),('Foto y video','Fotografía lifestyle y arquitectónica, dron, reels y campañas con guion y talento, producción 4K y corrección de color.'),('Redes y anuncios','Planeación mensual, redacción y publicación. Google Ads y Facebook Ads.'),('Web y apps','Landing pages, sitios web, sistemas personalizados y aplicaciones móviles.'),('Automatización con AI','Automatizamos procesos de tu negocio con inteligencia artificial.')],
go='Ver proyecto',back='Productos digitales',nx='Siguiente proyecto',flow=['Mensaje nuevo','Respuesta automática','Cita agendada'],drone='Dron',vid='Video promocional de Stay Social',play='Ver video con sonido',pause='Pausar vista previa',resume='Reanudar vista previa',
dig='<b>Productos digitales.</b> Plataformas y apps diseñadas por nuestro equipo.',
digi=[('Sequire','Plataforma para empresas que cotizan en bolsa','Ayuda a saber quiénes son los accionistas y a mantenerse en contacto con ellos. La rediseñamos con un sistema de diseño compartido y un tablero que cada persona acomoda a su manera.',None,'Prueba los filtros y el tema oscuro. Usa datos de muestra.'),
('EverBetterMe','App de salud preventiva','Ayuda a las personas mayores a cuidar su salud por su cuenta. Reúne sus datos clínicos, hábitos, metas y planes de cuidado en un solo lugar, y pueden responder con la voz en vez de escribir.',None,'Toca la pantalla para seguir el llenado por voz.')],
about='Somos de Mexicali y nos especializamos en hoteles e inmobiliarias'),
'en':dict(up='Back to top',claro='Switch to light mode',oscuro='Switch to dark mode',h1='<b>We make your business hard to scroll past.</b> With photo, video, 360° tours, websites and apps.',see='See tours',names='Clients',
work='<b>Step inside our work.</b> 360° tours we made for our clients.',ver='See {n} more {q}',q={'mas-recorridos':'tours','mas-productos':'projects'},cerrar='Close',ej='Example',lt='<b>More 360° tours</b>',ld='<b>More digital products</b>',
serv='<b>All your content, one team.</b> From script to publishing, and from website to ads.',
cards=[('360° tours','Matterport and custom tours, Google Street View, interactive labels and HDR capture.'),('Photo and video','Lifestyle and architectural photography, drone, reels and campaigns with scripts and talent, 4K production and color grading.'),('Social and ads','Monthly planning, copywriting and publishing. Google Ads and Facebook Ads.'),('Web and apps','Landing pages, websites, custom systems and mobile apps.'),('AI automation','We automate your business processes with artificial intelligence.')],
go='View project',back='Digital products',nx='Next project',flow=['New message','Automatic reply','Visit booked'],drone='Drone',vid='Stay Social promotional video',play='Watch with sound',pause='Pause preview',resume='Resume preview',
dig='<b>Digital products.</b> Platforms and apps designed by our team.',
digi=[('Sequire','Platform for public companies','It helps companies see who their shareholders are and stay in touch with them. We redesigned it with a shared design system and a dashboard each person can arrange their own way.',None,'Try the filters and the dark theme. It uses sample data.'),
('EverBetterMe','Preventive health app','It helps older adults look after their health on their own. Clinical data, habits, goals and care plans are in one place, and people can answer by voice instead of typing.',None,'Tap the screen to follow the voice input.')],
about='We are based in Mexicali and specialize in hotels and real estate')}
TEMA='document.documentElement.dataset.tema=(()=>{try{return localStorage.getItem("tema")}catch{}})()==="claro"?"claro":"oscuro"'
SOL='<svg viewBox="0 0 20 20" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.600" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><g class="sol"><circle cx="10" cy="10" r="3.600"/><path d="M10 2v1.500M10 16.500V18M2 10h1.500M16.500 10H18M4.300 4.300l1.100 1.100M14.600 14.600l1.100 1.100M4.300 15.700l1.100-1.100M14.600 5.400l1.100-1.100"/></g><path class="luna" d="M16.500 12A7 7 0 0 1 8 3.500a7 7 0 1 0 8.500 8.500z"/></svg>'
AR='<svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path d="M2 8h11M8.5 3.5 13 8l-4.500 4.500" fill="none" stroke="currentColor" stroke-width="1.700"/></svg>'
def pic(n,ws,c=''): return f'<img class="{c}" src="img/{n}-{ws[0]}.webp" width="600" height="450" alt="" loading="lazy">'
def art(k,x):
    if k==0: return f'<div class="a tour"><img src="img/jolla-1211.webp" width="1211" height="908" alt="" loading="lazy"><i class="dial"></i></div>'
    if k==1: return f'<div class="a photo"><div class="fr">{pic("recamara",[700])}<span>4K</span></div><div class="fr dr">{pic("torre",[700])}<span>{x["drone"]}</span></div></div>'
    if k==2:
        on={2:'canada',5:1,8:'metropol',11:2,14:1,17:'moseua',20:2,23:1,26:'agua'}
        return '<div class="a cal">'+''.join('<i'+(f' class="{"k" if on.get(i)==1 else "g"}"></i>' if isinstance(on.get(i),int) else '>'+(pic(on[i],[600]) if i in on else '')+'</i>') for i in range(28))+'</div>'
    if k==3: return f'<div class="a web"><div class="br"><u></u><div>{pic("dm1",[600])}<b></b><s></s><s></s><em></em></div></div><div class="ph">{pic("dm2",[600])}<b></b><s></s><em></em></div></div>'
    return '<ol class="a flow">'+''.join(f'<li>{f}</li>' for f in x['flow'])+'</ol>'
def dm(k,hint): return f'<figure class="dmf"><div class="dm" data-dm="{k}"></div><figcaption class="dhint">{TAP}<span>{hint}</span></figcaption></figure>'
def page(l):
    t=S[l]; x=X[l]; css=open('site.css').read()+open('demo.css').read(); js=open('site.js').read()
    def tl(sel,sizes): return ''.join(f'<li><a href="{C}{u}" target="_blank" rel="noopener"><span class="shot">{img(k,[600,1211],"",sizes,1211,908)}</span><strong>{n}</strong><span class="ty">{SM[TY[ty[0].split()[0]]]}{ty[l=="en"]}</span><em>{t["open"]}<span class="vh">, {t["newtab"]}</span></em></a></li>' for k,n,u,ty,w in sel)
    cards=''.join(f'<li class="c{i}"><h3>{h}</h3><p>{p}</p><div aria-hidden="true">{art(i,x)}</div></li>' for i,(h,p) in enumerate(x['cards']))
    sf='' if l=='es' else '-en'; (a1,a2)=x['digi']
    def dc(c,q,vis): return f'<li class="d-{c}"><h3><a href="{q[0].lower()}{sf}.html">{q[0]}</a></h3><strong>{q[1]}</strong><p>{q[2]}</p><span class="go" aria-hidden="true">{x["go"]}{AR}</span>{vis}</li>'
    digi=dc('plataforma',a1,dm('know',a1[4]))+dc('app',a2,dm('voz',a2[4]))
    def hoja(id,tit,n,items):
        if not n: return ''
        return f'''<button type="button" class="btn ln mas" data-hoja="{id}" aria-haspopup="dialog">{x["ver"].format(n=n,q=x["q"][id])}{AR}</button><dialog class="hoja" id="{id}" aria-labelledby="{id}-t"><div class="aire"></div><div class="panel"><div class="tapa"><i></i><h2 id="{id}-t">{tit}</h2><button type="button" class="cerrar" aria-label="{x["cerrar"]}"><svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path d="m3 3 10 10M13 3 3 13" fill="none" stroke="currentColor" stroke-width="1.700"/></svg></button></div>{items}</div></dialog>'''
    resto=[q for q in TOURS if q[0] not in PORTADA]
    ht=hoja('mas-recorridos',x['lt'],len(resto),f'<ul class="tours todos">{tl(resto,"(min-width:900px) 680px, 116vw")}</ul>')
    fic=''.join(f'<li>{mock(m,n)}<h3>{en if l=="en" else es}</h3><p>{ge if l=="en" else g}</p><span>{x["ej"]}</span></li>' for n,(m,es,en,g,ge) in enumerate(FICTICIOS)) if PRUEBA else ''
    hd=hoja('mas-productos',x['ld'],len(FICTICIOS) if PRUEBA else 0,f'<ul class="otros">{fic}</ul>')
    return f"""<!DOCTYPE html>
<html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t["title"]}</title><meta name="description" content="{t["desc"]}"><meta name="theme-color" content="#0d0d0d"><script>{TEMA}</script><meta property="og:title" content="{t["title"]}"><meta property="og:description" content="{t["desc"]}"><meta property="og:image" content="img/recamara-1400.webp">
<link rel="preload" href="fonts/hanken.woff2" as="font" type="font/woff2" crossorigin><link rel="expect" href="#fin" blocking="render"><style>{css}</style><script>{open("trans.js").read()}</script></head><body>
<a class="skip" href="#main">{t["skip"]}</a>
<header><div class="f"><a class="logo" href="#top"><img class="l-c" src="img/logo-negro.webp" width="520" height="{LH}" alt="Stay Social"><img class="l-o" src="img/logo-blanco.webp" width="520" height="{LH}" alt="Stay Social"></a><nav>{"".join(f'<a href="#{i}">{n}</a>' for i,n in t["nav"][:4])}</nav><a class="lang" href="{t["ohref"]}" lang="{t["ol"]}" hreflang="{t["ol"]}">{t["other"]}</a><button type="button" class="tema" aria-label="{x["claro"]}" data-c="{x["claro"]}" data-o="{x["oscuro"]}">{SOL}</button><a class="btn ln top" href="#contacto">{t["nav"][4][1]}</a></div></header>
<main id="main"><section class="hero" id="top"><canvas id="orb" aria-hidden="true"></canvas><div class="f"><h1>{x["h1"]}</h1><div class="acts">{wab(t,"dark")}<a class="btn ln" href="#trabajo">{x["see"]}</a></div></div></section>
<section class="work" id="trabajo"><div class="f"><div class="sh">{BIG["trabajo"]}<h2>{x["work"]}</h2></div><ul class="tours">{tl([q for q in TOURS if q[0] in PORTADA],"(min-width:900px) 680px, 116vw")}</ul>{ht}</div></section>
<section class="digital" id="digital"><div class="f"><div class="sh">{BIG["digital"]}<h2>{x["dig"]}</h2></div><ul class="duo">{digi}</ul>{hd}</div></section>
<section class="serv" id="servicios"><div class="f"><h2>{x["serv"]}</h2><ul class="cards">{cards}</ul></div></section>
<section class="about" id="nosotros"><div class="f"><h2>{x["about"]}</h2><p>{t["aboutp"]}</p><div class="promo"><video src="video/promo.mp4" poster="video/promo-poster.webp" width="1280" height="720" muted loop playsinline preload="metadata" aria-label="{x["vid"]}"></video><div class="ctl"><button type="button" class="play"><svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path d="M4 2.500v11l9-5.500z" fill="currentColor"/></svg>{x["play"]}</button><button type="button" class="pause" aria-label="{x["pause"]}" data-on="{x["pause"]}" data-off="{x["resume"]}"><svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path class="p1" d="M4 3h3v10H4zM9 3h3v10H9z" fill="currentColor"/><path class="p2" d="M4 2.500v11l9-5.500z" fill="currentColor"/></svg></button></div></div></div></section>
<section class="contact" id="contacto"><div class="f"><h2>{t["con"]}</h2><div class="ways"><div><h3>{t["waT"]}</h3>{was(t)}</div><div><h3>{t["mail"]}</h3><a href="mailto:info@staysocial.com.mx">info@staysocial.com.mx</a></div><div><h3>{t["soc"]}</h3><ul><li><a href="https://www.instagram.com/staysocialmx" target="_blank" rel="noopener">Instagram</a></li><li><a href="https://www.facebook.com/staysocialmx" target="_blank" rel="noopener">Facebook</a></li></ul></div></div></div></section></main>
<footer><div class="f"><img src="img/logo-blanco.webp" width="520" height="{LH}" alt="Stay Social" loading="lazy"><p>{t["place"]}</p></div></footer>
<div class="bar">{wab(t,"up")}</div><button type="button" class="subir off" aria-label="{x["up"]}">{AR}</button><script>{js}</script><script src="demo-seq.js"></script><script src="demo-ebm.js"></script><i id="fin" hidden></i></body></html>"""
from projects import P
def project(k,l):
    t=S[l]; x=X[l]; d=P[k][l]; sf='' if l=='es' else '-en'; home='index.html' if l=='es' else 'en.html'; css=open('site.css').read()+open('demo.css').read(); pc=css+open('project.css').read(); js=open('site.js').read().split('// Solo en la portada')[0]+'}'
    nk=P[k]['next']; nd=P[nk][l]; other=k+('-en' if l=='es' else '')+'.html'
    rows=''.join(f'<li><div class="tx"><h3>{h}</h3><p>{p}</p></div><div class="md">{"".join(dm(*q[1:]) for q in m)}</div></li>' for h,p,m in d['rows'])
    if 'bars' in d: r='<div class="bars">'+''.join(f'<div><strong>{n}</strong><div><span>{c}</span><i style="width:{n/51*100:.1f}%"></i></div></div>' for n,c in d['bars'])+'</div>'
    else: r='<ol class="grow">'+''.join(f'<li><strong>{a}</strong><span>{c}</span></li>' for a,c in d['resl'])+'</ol>'
    base=page(l); head_end=base.index('<main id="main">'); con=base[base.index('<section class="contact"'):base.index('</main>')]; tail=base[base.index('<footer>'):base.rindex('<script>')]
    top=base[:head_end].replace(t['title'],d['title']).replace(t['desc'],d['desc']).replace(css,pc).replace('href="#top"',f'href="{home}"').replace(f'href="{t["ohref"]}"',f'href="{other}"')
    if k=='everbetterme': top=top.replace('<style>','<link rel="preload" href="img/app/21.webp" as="image"><style>',1)
    for i,_ in t['nav'][:4]: top=top.replace(f'href="#{i}"',f'href="{home}#{i}"')
    return top+f"""<main id="main"><section class="phero"><div class="f"><a class="back" href="{home}#digital">{AR}{x["back"]}</a><h1>{d["h1"]}</h1>{dm(*d["hero"][1:])}</div></section>
<section class="facts"><dl class="f">{"".join(f"<div><dt>{a}</dt><dd>{c}</dd></div>" for a,c in d["facts"])}</dl></section>
<section class="prob"><div class="f"><h2>{d["prob"]}</h2><ul>{"".join(f"<li><h3>{a}</h3><p>{c}</p></li>" for a,c in d["pts"])}</ul></div></section>
<section class="how"><ol class="f">{rows}</ol></section>
<section class="res"><div class="f"><h2>{d["res"]}</h2>{r}<p class="note">{d["note"]}</p></div></section>
<section class="nxt"><a class="f" href="{nk}{sf}.html"><span>{x["nx"]}</span><strong><b>{nk=="sequire" and "Sequire" or "EverBetterMe"}</b>{AR}</strong></a></section>
{con}</main>{tail}<script>{js}</script><script src="{"demo-seq" if k=="sequire" else "demo-ebm"}.js"></script><i id="fin" hidden></i></body></html>"""
import shutil
for f in('demo-seq.js','demo-ebm.js'): shutil.copy(f,f'{SALIDA}/'+f)
open(f'{SALIDA}/index.html','w').write(page('es')); open(f'{SALIDA}/en.html','w').write(page('en'))
for k in P:
    open(f'{SALIDA}/{k}.html','w').write(project(k,'es')); open(f'{SALIDA}/{k}-en.html','w').write(project(k,'en'))
