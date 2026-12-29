// Demos de EverBetterMe: prototipo navegable y componentes
{
const ES=document.documentElement.lang==="es",T=(a,b)=>ES?a:b;
const TX={"Ask the clinic": "Preguntar a la clínica","An agent answers, and turns the answer into the next step.": "Un asistente responde y convierte la respuesta en el siguiente paso.","Messages are one tap away from the home screen.": "Los mensajes están a un toque del inicio.","ClinicConnect gathers every source at the clinic in one thread.": "ClinicConnect reúne a toda la clínica en una conversación.","She writes, or records a voice note.": "Escribe o graba una nota de voz.","The agent offers options, so she does not have to type.": "El asistente ofrece opciones para que no tenga que escribir.","The answer arrives with the actions that make sense now.": "La respuesta llega con las acciones que sirven en ese momento.","The calendar opens with the checkup already selected.": "El calendario se abre con la revisión ya elegida.","Book an appointment": "Agendar una cita","Date, time and preparation on one screen.": "Fecha, hora y preparación en una pantalla.","Appointments follow a timeline, month by month.": "Las citas siguen una línea de tiempo, mes por mes.","Available days and times share one screen.": "Los días y horarios disponibles están en una pantalla.","Preparation steps appear before she confirms.": "La preparación aparece antes de confirmar.","A clear message says what happens next.": "Un mensaje claro dice qué sigue.","The new visit waits for the clinic to accept it.": "La nueva cita espera a que la clínica la acepte.","Prepare for a visit": "Preparar una consulta","The clinic’s form becomes a short conversation.": "El formulario de la clínica se vuelve una conversación corta.","When the clinic accepts, a notification leads to the next task.": "Cuando la clínica acepta, un aviso lleva a la siguiente tarea.","Everything needed for the visit is in one place.": "Todo lo de la consulta está en un lugar.","She sees what it is for and how long it takes.": "Ve para qué sirve y cuánto tarda.","She answers by voice, or types if she prefers.": "Responde con la voz, o escribe si prefiere.","Two questions cover the whole form.": "Dos preguntas cubren todo el formulario.","She checks every answer and can edit it.": "Revisa cada respuesta y la puede editar.","The form is marked as completed. Consent is next.": "El formulario queda completo. Sigue el consentimiento.","Sign a consent": "Firmar un consentimiento","Read, accept and sign without printing anything.": "Leer, aceptar y firmar sin imprimir nada.","The consent is the last task before the visit.": "El consentimiento es la última tarea antes de la consulta.","It explains the purpose before the legal text.": "Explica el propósito antes del texto legal.","The full text comes first, and accepting it opens the signature.": "Primero va el texto completo. Al aceptarlo se abre la firma.","Sign here with your mouse or finger, or just tap the box.": "Firma con el mouse o el dedo, o solo toca el recuadro.","With both forms completed, she can confirm.": "Con los dos formularios listos, ya puede confirmar.","The visit is now scheduled.": "La consulta quedó agendada.","Manage medication": "Llevar los medicamentos","Today’s doses, and new medicines with reminders.": "Las dosis de hoy y nuevos medicamentos con recordatorio.","My Plan groups goals, activities and medication.": "My Plan agrupa metas, actividades y medicamentos.","Doses are grouped by hour, and taken ones move to the end.": "Las dosis se agrupan por hora y las tomadas pasan al final.","Adding a medicine uses lists more than typing.": "Agregar un medicamento usa más listas que texto.","Units are chosen, never typed.": "Las unidades se eligen, nunca se escriben.","The dosing interval is one choice from a list.": "El intervalo se elige de una lista.","The button turns on once every field is complete.": "El botón se activa cuando todo está completo.","Desktop dashboard": "Versión de escritorio","The same system on a larger screen. The menu opens the flows.": "El mismo sistema en una pantalla grande. El menú abre los recorridos.","Each health metric has its own visual.": "Cada indicador de salud tiene su propia gráfica.","Buy from the plan": "Comprar desde el plan","Choose a product, set a recurring delivery and check out.": "Elige un producto, programa la entrega y paga.","The treatment plan sits above every other product.": "El plan de tratamiento va antes que los demás productos.","She can order the whole plan at once, or open one product.": "Puede pedir todo el plan o abrir un producto.","Recurrent delivery appears before the product photo.": "La entrega recurrente aparece antes de la foto.","Each option shows its discount before she chooses.": "Cada opción muestra su descuento antes de elegir.","The new price appears right away.": "El precio nuevo aparece de inmediato.","A clear confirmation, with the cart one tap away.": "Una confirmación clara, con el carrito a un toque.","The delivery frequency can still change inside the cart.": "La frecuencia todavía se puede cambiar en el carrito.","Payment, address and total fit in one summary.": "Pago, dirección y total caben en un resumen.","The order number confirms the purchase.": "El número de pedido confirma la compra.","Track the order": "Seguir el pedido","Three steps show where the package is.": "Tres pasos muestran dónde va el paquete.","Orders are grouped by date, and recurring ones are marked.": "Los pedidos se agrupan por fecha y los recurrentes llevan una marca.","Tap the tracker to see the package move.": "Toca el seguimiento para ver avanzar el paquete.","The package is on its way. Tap once more.": "El paquete va en camino. Toca otra vez.","Once it arrives, she can buy it again.": "Cuando llega, lo puede volver a comprar.","The button turns on once it is signed.": "El botón se activa cuando ya está firmado.","She sets language, font and contrast first.": "Primero elige idioma, letra y contraste.","Voice Fill is explained once, before it is needed.": "El llenado por voz se explica una vez, antes de usarlo.","She turns it on for this activity.": "Lo activa para esta actividad.","The agent asks and listens, like an interview.": "El asistente pregunta y escucha, como en una entrevista.","Each question can be replayed, saved or skipped.": "Cada pregunta se puede repetir, guardar u omitir.","Nothing is sent until she reviews it.": "Nada se envía hasta que lo revisa."};
const tr=s=>ES?TX[s]||s:s;
const calm=matchMedia('(prefers-reduced-motion:reduce)'),EZ='cubic-bezier(.32,.72,0,1)';
const FX=(fx,box)=>{
  let run=0;
  const end=()=>{run++;fx.replaceChildren()};
  const an=(e,k,duration,delay=0,easing=EZ)=>e.animate(k,{duration,delay,easing,fill:'both'}).finished;
  const layer=(img,top=0,cls='o')=>{const l=document.createElement('div');l.className='l '+cls;if(typeof img==='string'){const i=new Image();i.src=img;i.alt='';img=i}else{img=img.cloneNode?img:img}img.style.top=-top+'px';l.append(img);return l};
  // Slice of a screen, in 600px design units
  const cut=(img,y0,y1,x0=0,x1=600)=>{const u=box.clientWidth/600,h=box.clientHeight,l=layer(img,0,'');l.style.clipPath=`inset(${y0*u}px ${(600-x1)*u}px ${Math.max(0,h-y1*u)}px ${x0*u}px)`;return l};
  const fade=(l,ms,d=0,y=0)=>an(l,[{opacity:0,transform:`translateY(${y}px)`},{opacity:1,transform:'none'}],ms,d,'ease-out');
  const play=async(type,old,top,to,o={},tap)=>{
    end();const me=run,u=box.clientWidth/600;if(calm.matches&&type!=='none')type='fade';
    const a=layer(old,top),b=layer(to);if(o.keep)a.append(...o.keep);const sh=document.createElement('div');sh.className='shade';
    const all=[];let go;
    if(type==='push'){all.push(a,b);a.append(sh);b.style.transform='translateX(100%)';b.style.boxShadow='0 0 24px rgb(0 0 0/.18)';
      go=()=>[an(a,[{transform:'none'},{transform:'translateX(-28%)'}],440),an(sh,[{opacity:0},{opacity:.18}],440),an(b,[{transform:'translateX(100%)'},{transform:'none'}],440)]}
    else if(type==='back'){all.push(b,a);b.append(sh);
      go=()=>[an(b,[{transform:'translateX(-28%)'},{transform:'none'}],440),an(sh,[{opacity:.18},{opacity:0}],440),an(a,[{transform:'none'},{transform:'translateX(100%)'}],440)]}
    else if(type==='sheet'){all.push(a,b);a.append(sh);b.style.transform='translateY(100%)';b.style.borderRadius='26px 26px 0 0';
      go=()=>[an(a,[{transform:'none'},{transform:'scale(.93)'}],520),an(sh,[{opacity:0},{opacity:.35}],520),an(b,[{transform:'translateY(100%)'},{transform:'none'}],520)]}
    else if(type==='drop'){ // a list closes, the form updates, the next list opens
      const base=layer(o.base||to),nw=o.open?cut(to,...o.open):null;all.push(a,base);base.style.opacity=0;
      if(o.shut){const c=cut(old.src,...o.shut);all.push(c);const p=c.style.clipPath,q=cut(old.src,o.shut[0],o.shut[0],o.shut[2],o.shut[3]).style.clipPath;c._={p,q}}
      if(nw){nw.style.opacity=0;all.push(nw)}
      go=()=>{const r=[an(base,[{opacity:0},{opacity:1}],120)],c=all.find(x=>x._);
        if(c)r.push(an(c,[{clipPath:c._.p,opacity:1},{clipPath:c._.q,opacity:.6}],240),an(c,[{visibility:'visible'},{visibility:'hidden'}],1,240));
        if(nw){const p=nw.style.clipPath,q=cut(to,o.open[0],o.open[0]+4,o.open[2],o.open[3]).style.clipPath;r.push(an(nw,[{clipPath:q,opacity:1},{clipPath:p,opacity:1}],320,520))}
        else r.push(an(base,[{opacity:1},{opacity:1}],320));return r}}
    else if(type==='fill'){ // fields complete one by one
      all.push(a);const p=o.rows.map(r=>{const c=cut(to,...r);c.style.opacity=0;all.push(c);return c});
      go=()=>p.map((c,i)=>fade(c,260,120+i*380))}
    else if(type==='chat'){
      const m=document.createElement('div');m.className='l o';m.style.clipPath=cut(to,141,1120).style.clipPath;
      const f=cut(old.src,...o.from),n=cut(to,...o.first),v=cut(to,...o.ava),t=cut(to,...o.txt),hd=cut(to,0,141),cp=cut(to,1120,1300);
      const d=document.createElement('div');d.className='dots';d.innerHTML='<i></i><i></i><i></i>';d.style.cssText=`left:${88*u}px;top:${(o.ava[0]+12)*u}px;opacity:0`;
      n.style.opacity=v.style.opacity=t.style.opacity=0;m.append(f,n,v,d,t);
      const bg=document.createElement('div');bg.className='l o';all.push(bg,m,hd,cp);a._skip=1;
      const s=o.shift*u;
      go=()=>[an(f,[{transform:'none'},{transform:`translateY(${-s}px)`}],480),an(n,[{transform:`translateY(${s}px)`,opacity:0},{opacity:1,offset:.35},{transform:'none',opacity:1}],480),
        fade(v,200,560),fade(d,200,560),an(d,[{opacity:1},{opacity:0}],120,1480),fade(t,340,1580,10)]}
    else if(type==='done'){all.push(a);const bg=document.createElement('div');bg.className='l o';const [ic,tx,bt]=(o.b||[[300,430],[500,780],[1110,1240]]).map(r=>cut(to,...r));all.push(bg,ic,tx,bt);[bg,ic,tx,bt].forEach(x=>x.style.opacity=0);
      ic.style.transformOrigin='50% 28%';
      go=()=>[an(bg,[{opacity:0},{opacity:1}],220),an(ic,[{opacity:0,transform:'scale(.5)'},{opacity:1,transform:'scale(1.12)',offset:.6},{opacity:1,transform:'none'}],520,180),fade(tx,380,480,16),fade(bt,320,760,10)]}
    else if(type==='toast'){const g=layer(o.base),n=cut(to,0,262);all.push(a,g,n);g.style.opacity=0;const h=270*u;n.style.transform=`translateY(-${h}px)`;
      go=()=>[an(g,[{opacity:0},{opacity:1}],280,0,'ease-out'),an(n,[{transform:`translateY(-${h}px)`},{transform:'none'}],560,620,'cubic-bezier(.2,1.2,.4,1)')]}
    else if(type==='listen'){all.push(a,b);b.style.transform='translateX(100%)';b.style.boxShadow='0 0 24px rgb(0 0 0/.18)';
      const rg=[0,1,2,3].map(()=>{const r=document.createElement('div');r.className='ring';r.style.left=o.mic[0]*u+'px';r.style.top=o.mic[1]*u-top+'px';a.append(r);return r});
      let rows=[];if(o.rows){b.replaceChildren();b.append(cut(to,0,200),cut(to,1150,1300));rows=o.rows.map(r=>{const c=cut(to,...r);c.style.opacity=0;b.append(c);return c})}
      go=()=>[...rg.map((r,i)=>an(r,[{transform:'scale(.7)',opacity:.9},{transform:'scale(2.1)',opacity:0}],760,i*230,'ease-out')),an(a,[{transform:'none'},{transform:'translateX(-28%)'}],440,1300),an(b,[{transform:'translateX(100%)'},{transform:'none'}],440,1300),...rows.map((c,i)=>fade(c,300,1640+i*110,12))]}
    else if(type==='track'){const n=cut(to,430,576);all.push(a,n);const f=cut(to,430,576,0,30).style.clipPath,t=n.style.clipPath;n.style.clipPath=f;
      go=()=>[an(n,[{clipPath:f},{clipPath:t}],1100,120,'ease-in-out')]}
    else if(type==='box'){ // the product drops into the parcel
      const bg=document.createElement('div');bg.className='l o';const hd=cut(to,0,110),bx=cut(to,480,600),tx=cut(to,630,830),pr=cut(old.src,430,530,56,142);all.push(a,bg,hd,bx,tx,pr);[bg,hd,bx,tx].forEach(x=>x.style.opacity=0);
      pr.style.transformOrigin=`${99*u}px ${480*u}px`;bx.style.transformOrigin=`${300*u}px ${585*u}px`;
      go=()=>[an(bg,[{opacity:0},{opacity:1}],260),fade(hd,260),fade(bx,300,140),
        an(pr,[{transform:'none',opacity:1},{transform:`translate(${201*u}px,${-150*u}px) scale(1.5)`,opacity:1,offset:.55},{transform:`translate(${201*u}px,${62*u}px) scale(.45)`,opacity:1,offset:.95},{transform:`translate(${201*u}px,${66*u}px) scale(.4)`,opacity:0}],900,160,'ease-in-out'),
        an(bx,[{transform:'none',opacity:1},{transform:'scale(1.1,.88)',opacity:1},{transform:'scale(.97,1.05)',opacity:1},{transform:'none',opacity:1}],380,1040,'ease-out'),fade(tx,340,1240,12)]}
    else if(type==='down'){all.push(b,a);b.append(sh);
      go=()=>[an(b,[{transform:'scale(.93)'},{transform:'none'}],460),an(sh,[{opacity:.35},{opacity:0}],460),an(a,[{transform:'none'},{transform:'translateY(100%)'}],460)]}
    else{all.push(a,b);b.style.opacity=0;go=()=>[an(b,[{opacity:0},{opacity:1}],320,0,'ease-out')]}
    fx.append(...all);
    if(tap){const r=document.createElement('div');r.className='rip';r.style.left=tap[0]+'px';r.style.top=tap[1]+'px';fx.append(r);an(r,[{transform:'scale(.3)',opacity:1},{transform:'scale(1.5)',opacity:0}],380,0,'ease-out')}
    await Promise.all([...fx.querySelectorAll('img')].map(i=>i.decode().catch(()=>{})));
    if(me!==run)return;
    try{await Promise.all(go())}catch{return}
    if(me===run)end()};
  return{play,end}};
const cap=(e,t)=>{e.textContent=t;e.animate([{opacity:0,transform:'translateY(6px)'},{opacity:1,transform:'none'}],{duration:calm.matches?1:320,easing:'ease-out'})};
const at=(e,box)=>{if(!e.detail)return;const r=box.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]};

const V=[
['img/app/11.webp','She sets language, font and contrast first.'],
['img/app/12.webp','Voice Fill is explained once, before it is needed.'],
['img/app/13.webp','She turns it on for this activity.'],
['img/app/14.webp','The agent asks and listens, like an interview.'],
['img/app/15.webp','Each question can be replayed, saved or skipped.'],
['img/app/16.webp','Nothing is sent until she reviews it.']];
const FLOWS={
msg:['Ask the clinic','An agent answers, and turns the answer into the next step.',[
['img/app/21.webp',1300,[338,18,60,64],'Messages are one tap away from the home screen.','fade',{},[]],
['img/app/22.webp',1300,[25,153,550,128],'ClinicConnect gathers every source at the clinic in one thread.','sheet',{},[[510,38,64,64]]],
['img/app/23.webp',1300,[497,1145,78,78],'She writes, or records a voice note.','push',{},[[25,38,60,64]]],
['img/app/24.webp',1300,[89,965,203,66],'The agent offers options, so she does not have to type.','chat',{from:[880,1100],shift:550,first:[540,800],ava:[815,885,0,84],txt:[815,1090,84,600]},[[25,38,60,64]]],
['img/app/25.webp',1300,[89,889,309,65],'The answer arrives with the actions that make sense now.','chat',{from:[141,1100],shift:307,first:[655,727,85,295],ava:[803,872,0,84],txt:[795,1090,84,600]},[[25,38,60,64]]],
['img/app/26.webp',1305,0,'The calendar opens with the checkup already selected.','push',{},[[26,1139,160,90]]]]],
app:['Book an appointment','Date, time and preparation on one screen.',[
['img/app/27.webp',1300,[229,1133,346,90],'Appointments follow a timeline, month by month.','fade',{},[]],
['img/app/28.webp',1662,[267,652,67,78],'Available days and times share one screen.','push',{},[[26,1496,160,90]]],
['img/app/29.webp',3532,[212,3362,362,90],'Preparation steps appear before she confirms.','fill',{rows:[[200,300],[560,735],[1100,1300]]},[[26,3362,160,90]]],
['img/app/30.webp',1300,[206,1133,188,90],'A clear message says what happens next.','done',{},[]],
['img/app/31.webp',1842,0,'The new visit waits for the clinic to accept it.','push',{},[]]]],
pre:['Prepare for a visit','The clinic’s form becomes a short conversation.',[
['img/app/32.webp',1842,[134,163,224,65],'When the clinic accepts, a notification leads to the next task.','toast',{base:'img/app/33.webp'},[]],
['img/app/34.webp',3117,[52,832,497,111],'Everything needed for the visit is in one place.','push',{},[[26,2950,160,90]]],
['img/app/35.webp',1300,[285,1094,233,90],'She sees what it is for and how long it takes.','push',{},[[85,1094,170,90]]],
['img/app/36.webp',1300,[248,1151,104,104],'She answers by voice, or types if she prefers.','push',{},[[498,38,64,64],[99,1177,78,78]]],
['img/app/37.webp',1300,[248,1177,104,104],'Two questions cover the whole form.','listen',{mic:[300,1203]},[[498,38,64,64],[99,1203,78,78]]],
['img/app/38.webp',1483,[138,1316,324,91],'She checks every answer and can edit it.','listen',{mic:[300,1229],rows:[[215,340],[350,540],[549,700],[708,924],[932,1110]]},[]],
['img/app/39.webp',3117,[52,943,497,111],'The form is marked as completed. Consent is next.','push',{go:'con'},[]]]],
con:['Sign a consent','Read, accept and sign without printing anything.',[
['img/app/40.webp',3117,[52,943,497,111],'The consent is the last task before the visit.','fade',{},[]],
['img/app/41.webp',1300,[285,1094,233,90],'It explains the purpose before the legal text.','push',{},[[85,1094,170,90]]],
['img/app/42.webp',4676,[26,4363,540,90],'The full text comes first, and accepting it opens the signature.','push',{},[[50,4505,150,90]]],
['img/app/43.webp',1300,0,'Sign here with your mouse or finger, or just tap the box.','fade',{sign:1},[[50,1133,160,90]]],
['img/app/44.webp',1300,[213,1133,362,90],'With both forms completed, she can confirm.','push',{},[]],
['img/app/45.webp',1747,0,'The visit is now scheduled.','push',{},[]]]],
med:['Manage medication','Today’s doses, and new medicines with reminders.',[
['img/app/46.webp',1514,[26,897,549,90],'My Plan groups goals, activities and medication.','fade',{},[]],
['img/app/47.webp',2443,[26,2149,549,90],'Doses are grouped by hour, and taken ones move to the end.','sheet',{},[[510,38,64,64],[200,2285,200,90]]],
['img/app/48.webp',1300,[27,432,546,77],'Adding a medicine uses lists more than typing.','push',{},[[100,1133,150,90]]],
['img/app/49.webp',1300,[27,596,260,76],'Units are chosen, never typed.','drop',{base:'img/app/50.webp',shut:[354,894,24,576],open:[517,981,24,290]},[[100,1133,150,90]]],
['img/app/51.webp',1461,[27,755,546,77],'The dosing interval is one choice from a list.','drop',{base:'img/app/52.webp',shut:[517,981,24,290],open:[678,1141,24,576]},[[100,1295,150,90]]],
['img/app/53.webp',1300,0,'The button turns on once every field is complete.','drop',{shut:[678,1141,24,576]},[[100,1133,150,90]]]]],
desk:['Desktop dashboard','The same system on a larger screen. The menu opens the flows.',0]};
const STORE={
buy:['Buy from the plan','Choose a product, set a recurring delivery and check out.',[
['img/app/54.webp',1949,[20,358,560,64],'The treatment plan sits above every other product.','fade',{},[]],
['img/app/55.webp',1300,[26,308,548,315],'She can order the whole plan at once, or open one product.','push',{},[[26,141,64,64]]],
['img/app/56.webp',1300,[26,231,548,89],'Recurrent delivery appears before the product photo.','push',{},[[26,141,64,64]]],
['img/app/57.webp',1300,[26,589,548,128],'Each option shows its discount before she chooses.','push',{},[[26,141,64,64]]],
['img/app/58.webp',1300,[26,1133,548,89],'The new price appears right away.','fill',{rows:[[585,720],[435,545],[1130,1226]]},[[26,141,64,64]]],
['img/app/59.webp',1300,[313,727,261,89],'A clear confirmation, with the cart one tap away.','box',{},[]],
['img/app/60.webp',1565,[26,1399,537,89],'The delivery frequency can still change inside the cart.','push',{},[[510,141,64,64]]],
['img/app/61.webp',1989,[26,1823,548,89],'Payment, address and total fit in one summary.','push',{},[[26,141,64,64]]],
['img/app/62.webp',1300,0,'The order number confirms the purchase.','done',{b:[[405,535],[570,760],[780,890]]},[]]]],
trk:['Track the order','Three steps show where the package is.',[
['img/app/63.webp',1300,[26,320,548,208],'Orders are grouped by date, and recurring ones are marked.','fade',{},[]],
['img/app/64.webp',1706,[26,430,548,146],'Tap the tracker to see the package move.','push',{},[[26,141,64,64]]],
['img/app/65.webp',1706,[26,430,548,146],'The package is on its way. Tap once more.','track',{},[[26,141,64,64]]],
['img/app/66.webp',1706,0,'Once it arrives, she can buy it again.','track',{},[]]]]};
[FLOWS,STORE].forEach(F=>Object.values(F).forEach(f=>{f[0]=tr(f[0]);f[1]=tr(f[1]);if(f[2])f[2].forEach(s=>s[3]=tr(s[3]))}));V.forEach(v=>v[1]=tr(v[1]));
const Explorer=(root,F)=>{
const $=i=>root.querySelector('.x-'+i);
let fk=Object.keys(F)[0],fi=0;const scr=$('scr'),inn=$('in'),dev=$('dev');
$('tabs').innerHTML=Object.entries(F).map(([k,f])=>`<button type="button" data-f="${k}"><b>${f[0]}</b><span>${f[1]}</span></button>`).join('');
const px=(r,W,H)=>`left:${r[0]/W*100}%;top:${r[1]/H*100}%;width:${r[2]/W*100}%;height:${r[3]/H*100}%`;
const hv=()=>{const h=inn.querySelector('.hot');if(!h||fk==='desk')return 1;const a=h.getBoundingClientRect(),b=scr.getBoundingClientRect();return a.top<b.bottom-8&&a.bottom>b.top+8};
const cue=()=>{$('more').hidden=!!hv()};
const toHot=()=>{const h=inn.querySelector('.hot');if(h)scr.scrollTo({top:h.offsetTop+h.offsetHeight/2-scr.clientHeight/2,behavior:'smooth'})};
const xfx=FX($('fx'),scr);
const draw=(how,tap)=>{
  const old=inn.querySelector('img'),top=scr.scrollTop,was=dev.className,keep=[...inn.querySelectorAll('.stay')];keep.forEach(x=>{x.style.animation='none';x.style.boxShadow='none'});xfx.end();
  $('tabs').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.f===fk));
  const d=fk==='desk';dev.className='x-dev '+(d?'desk':'phone');
  if(how==='tab'&&(d||was.includes('desk'))){how='';dev.animate([{opacity:0,transform:'scale(.95)'},{opacity:1,transform:'none'}],{duration:calm.matches?1:420,easing:EZ})}
  if(d){inn.innerHTML=`<img src="img/app/67.webp" width="1600" height="1014" alt="Desktop dashboard with six health metrics">`+[['med','My plan',[10,71,282,68]],['app','Appointments',[10,141,282,68]],['msg','Messages',[1376,16,50,50]]].map(([k,n,r])=>`<button class="hot" data-go="${k}" aria-label="${T('Abrir','Open')} ${n}" style="${px(r,1600,1014)}"></button>`).join('');
    scr.scrollTop=0;cap($('ecap'),tr('Each health metric has its own visual.'));$('eres').hidden=true;$('more').hidden=true;return}
  const [im,H,r,c,kind,opt,bk]=F[fk][2][fi];
  inn.innerHTML=`<img src="${im}" width="600" height="${H}" alt="${c}">`+(r?`<button class="hot" aria-label="${T('Siguiente','Next')}: ${c}" style="${px(r,600,H)}"></button>`:'')+bk.map(z=>`<button class="bk" aria-label="${T('Regresar','Go back')}" style="${px(z,600,H)}"></button>`).join('');
  scr.scrollTop=0;cap($('ecap'),c);
  if(how&&old)xfx.play(how==='next'?kind:how==='tab'?(kind==='toast'?kind:'fade'):how,old,top,im,{...(how==='next'||kind==='toast'?opt:{}),keep},tap);
  if(opt.sign)pad(H);$('eres').hidden=!!r&&!opt.go||!!opt.sign;cue()};
// Signature: draw it, or tap to see one being drawn
const SG='M95 225C105 170 120 110 132 108C142 108 138 190 142 215C150 170 172 112 184 110C194 110 184 200 196 224C202 234 214 218 222 205C232 185 256 180 254 198C250 225 222 236 224 214C226 196 250 184 256 190C252 210 250 228 262 226C272 222 276 206 286 196C296 184 312 186 308 202C302 224 282 230 284 212C288 196 306 186 312 190C308 230 300 276 284 274C272 268 300 236 326 210C338 186 354 186 350 202C344 224 324 230 326 212C330 196 348 186 354 190C350 230 342 276 326 274C314 268 342 236 370 212C376 202 380 194 382 192C376 214 374 228 384 226C394 222 402 212 408 208C424 204 432 186 420 186C406 188 400 226 420 228C438 228 452 208 478 200';
const pad=H=>{
  const c=document.createElement('canvas');c.width=1112;c.height=640;c.className='pad stay';c.tabIndex=0;c.setAttribute('role','button');c.setAttribute('aria-label','Signature box. Press Enter to sign');c.style.cssText=px([22,635,556,320],600,H);inn.append(c);
  const g=c.getContext('2d');Object.assign(g,{lineWidth:6,lineCap:'round',lineJoin:'round',strokeStyle:'#0b1030'});
  let p=null,len=0,auto=0;
  const xy=e=>{const r=c.getBoundingClientRect();return[(e.clientX-r.left)/r.width*1112,(e.clientY-r.top)/r.height*640]};
  const line=(a,b)=>{g.beginPath();g.moveTo(...a);g.lineTo(...b);g.stroke()};
  const signed=()=>{if(c.classList.contains('ok')||!c.isConnected)return;c.classList.add('ok');
    inn.insertAdjacentHTML('beforeend',`<img class="sg stay" alt="" src="img/app/68.webp" style="${px([240,1132,324,91],600,H)}"><img class="sg stay" alt="" src="img/app/69.webp" style="${px([415,656,120,50],600,H)}"><button class="hot sx" aria-label="Save and continue" style="${px([240,1132,324,91],600,H)}"></button><button class="clr sx" aria-label="Clear signature" style="position:absolute;${px([405,646,140,70],600,H)}"></button>`);
    cap($('ecap'),tr('The button turns on once it is signed.'))};
  const scribble=()=>{if(auto||c.classList.contains('ok'))return;const id=auto=Math.random(),s=document.createElementNS('http://www.w3.org/2000/svg','path');s.setAttribute('d',SG);const L=s.getTotalLength(),t0=performance.now(),ms=calm.matches?1:1300;let d=0;g.clearRect(0,0,1112,640);
    const f=t=>{if(auto!==id||!c.isConnected)return;const to=Math.min(1,Math.max(0,t-t0)/ms)*L;while(d<to){const a=s.getPointAtLength(d);d=Math.min(to,d+3);const b=s.getPointAtLength(d);line([a.x*2,a.y*2],[b.x*2,b.y*2])}if(d<L)requestAnimationFrame(f);else{auto=0;signed()}};requestAnimationFrame(f)};
  c.onpointerdown=e=>{if(auto)return;e.preventDefault();try{c.setPointerCapture(e.pointerId)}catch{}p=xy(e);if(!c.classList.contains('ok'))len=0};
  c.onpointermove=e=>{if(!p)return;const q=xy(e);len+=Math.hypot(q[0]-p[0],q[1]-p[1]);line(p,q);p=q};
  c.onpointerup=c.onpointercancel=()=>{if(!p)return;p=null;if(len<30)scribble();else signed()};
  c.onkeydown=e=>{if(e.key==='Enter')scribble()};
  c.wipe=()=>{auto=0;len=0;g.clearRect(0,0,1112,640);c.classList.remove('ok');inn.querySelectorAll('.sg,.sx').forEach(x=>x.remove());cap($('ecap'),F.con[2][3][3])}};
const open=(k,i=0,how='tab',tap)=>{fk=k;fi=i;draw(how,tap)};
$('fx').onclick=()=>xfx.end();
$('tabs').onclick=e=>{const b=e.target.closest('button');if(b)open(b.dataset.f)};
$('eres').onclick=()=>open(fk);$('more').onclick=toHot;
scr.addEventListener('scroll',cue,{passive:true});addEventListener('resize',cue);
inn.onclick=e=>{const h=e.target.closest('.hot');if(h){const kb=!e.detail;const g=fk!=='desk'&&F[fk][2][fi][5].go;if(h.dataset.go)open(h.dataset.go);else if(g)open(g,1,'next',at(e,scr));else{fi++;draw('next',at(e,scr))}if(kb)inn.querySelector('.hot')?.focus({preventScroll:true});return}
  if(e.target.closest('.clr')){inn.querySelector('.pad').wipe();return}if(e.target.closest('.pad'))return;
  if(e.target.closest('.bk')){const k=F[fk][2][fi][4];fi--;draw({push:'back',sheet:'down'}[k]||'fade',at(e,scr));return}
  const n=inn.querySelector('.hot');if(!n)return;if(!hv())toHot();n.classList.add('ping');setTimeout(()=>n.classList.remove('ping'),350)};
draw();
};

// Teléfono paso a paso: se toca la pantalla o los botones
const Steps=(el,A,kinds)=>{el.innerHTML=`<div class="st2"><button type="button" class="phone" aria-label="${T("Siguiente pantalla","Next screen")}">${A.map(a=>`<img src="${a[0]}" width="600" height="1300" alt="">`).join("")}<div class="fx"></div></button><div><div class="cnt"></div><div class="cp" aria-live="polite"></div><div class="sbt"><button type="button" class="pv">${T("Atrás","Back")}</button><button type="button" class="nx"></button></div></div></div>`;
 const q=s=>el.querySelector(s),ph=q(".phone"),fx=FX(q(".fx"),ph),im=[...ph.querySelectorAll(":scope>img")];let v=0;
 const show=(n,tap)=>{const was=v;v=(n+A.length)%A.length;if(v!==was){const o=new Image();o.src=A[was][0];o.alt="";fx.play(n===A.length?"fade":v>was?kinds[v]:kinds[was]==="push"?"back":"fade",o,0,A[v][0],{},tap)}im.forEach((x,i)=>x.classList.toggle("on",i===v));cap(q(".cp"),A[v][1]);q(".cnt").textContent=`${v+1} ${T("de","of")} ${A.length}`;q(".pv").disabled=!v;q(".nx").textContent=v===A.length-1?T("Empezar de nuevo","Start again"):T("Siguiente","Next")};
 q(".nx").onclick=()=>show(v+1);q(".pv").onclick=()=>show(v-1);
 ph.onclick=e=>{const r=ph.getBoundingClientRect(),back=e.detail&&v&&e.clientY>r.top+r.height*.82&&e.clientX<r.left+r.width*.45&&v<A.length-1;show(v+(back?-1:1),at(e,ph))};show(0)};
const Exp=(el,F)=>{el.innerHTML=`<div class="xp"><div class="x-tabs" role="group" aria-label="${T("Recorridos de la app","App flows")}"></div><div class="x-stage"><div class="x-dev phone"><div class="x-scr" tabindex="0" role="group" aria-label="${T("Pantalla de la app","App screen")}"><div class="x-in"></div></div><div class="x-fx fx"></div><button type="button" class="x-more" hidden>${T("Bajar","Scroll down")}</button></div><div class="x-ecap" aria-live="polite"></div><button type="button" class="x-eres" hidden>${T("Empezar de nuevo","Start again")}</button></div></div>`;Explorer(el,F)};
const M={
app:el=>Exp(el,FLOWS),tienda:el=>Exp(el,STORE),voz:el=>Steps(el,V,["","push","push","fade","fade","push"]),
actividad:el=>Steps(el,[["img/app/1.webp",T("Una bienvenida corta, sin pedir nada todavía.","A short welcome that asks for nothing yet.")],["img/app/8.webp",T("Cada actividad dice cuánto tarda antes de empezar.","Each activity says how long it takes before it starts.")],["img/app/9.webp",T("Se puede guardar y seguir después.","It can be saved and finished later.")]],["","push","push"]),
modos(el){el.innerHTML=`<div class="mo"><div class="mset">${[["comfort",T("Letra cómoda","Comfort font")],["night",T("Tema nocturno","Night theme")],["contrast",T("Alto contraste","High contrast")]].map(m=>`<button type="button" role="switch" aria-checked="false" data-m="${m[0]}">${m[1]}<i></i></button>`).join("")}</div><div class="ui" lang="en"><div class="hi">Welcome, <b>Maggie!</b></div><div class="cd"><b>Heart rate</b><div class="nu">97 <small>BPM</small></div><span>1 hour ago</span></div><div class="cd"><b>Tell us about yourself</b><span>About 5 minutes. You can save and finish later.</span></div><div class="cta">Continue</div></div></div>`;
 el.querySelectorAll("[data-m]").forEach(b=>b.onclick=()=>{const on=b.getAttribute("aria-checked")!=="true";b.setAttribute("aria-checked",on);el.querySelector(".ui").classList.toggle(b.dataset.m,on)})},
familia(el){el.innerHTML=`<div class="seg big" role="group" aria-label="${T("Comparar","Compare")}"><button type="button">${T("Formulario","Form")}</button><button type="button">${T("Propuesta con voz","Voice proposal")}</button></div><div class="fa"></div>`;const B=[...el.querySelectorAll(".seg button")],f=el.querySelector(".fa");
 const L=["Hypertension","Obesity","Diabetes","Stroke","Autoimmune disease","Arthritis","Kidney disease","Thyroid problems","Seizures/Epilepsy","Psychiatric disorders"];
 const go=i=>{B.forEach((b,k)=>b.setAttribute("aria-pressed",k===i));if(i)Steps(f,[["img/app/19.webp",T("Dos preguntas abiertas, en voz alta.","Two open questions, out loud.")],["img/app/20.webp",T("Al final revisa un resumen y lo puede editar.","At the end she checks a summary and can edit it.")]],["","push"]);
  else{f.innerHTML=`<div class="st2"><div class="phone fl"><div class="in" lang="en" tabindex="0" role="group" aria-label="Family History"><b>Family History</b><span>Mother</span>${L.map(x=>`<label><input type="checkbox">${x}</label>`).join("")}</div></div><div><div class="cnt"></div><div class="cp">${T("Diez casillas por cada familiar, y la lista se repite.","Ten checkboxes for each relative, and the list repeats.")}</div></div></div>`;const n=()=>f.querySelector(".cnt").textContent=`${f.querySelectorAll(":checked").length} ${T("de","of")} 10 ${T("marcadas","checked")}`;f.onchange=n;n()}};B.forEach((b,i)=>b.onclick=()=>go(i));go(0)}
};
// Se montan al acercarse, para no descargar pantallas que nadie ve
const io=new IntersectionObserver(x=>x.forEach(e=>{if(e.isIntersecting){io.unobserve(e.target);M[e.target.dataset.dm](e.target)}}),{rootMargin:"500px"});
document.querySelectorAll("[data-dm]").forEach(el=>{const f=M[el.dataset.dm];if(!f)return;const go=()=>{if(el.firstChild)return;io.unobserve(el);f(el)};if(el.closest(".phero"))go();else{io.observe(el);el.addEventListener("montar",go,{once:true})}});
}
