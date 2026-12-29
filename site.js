{
const $=s=>document.querySelector(s),all=s=>document.querySelectorAll(s),calm=matchMedia("(prefers-reduced-motion:reduce)");
// Modo claro u oscuro. El valor inicial se pone en el <head> para que no parpadee
const raiz=document.documentElement,tema=$(".tema"),ver=()=>{const c=raiz.dataset.tema==="claro";tema.setAttribute("aria-label",c?tema.dataset.o:tema.dataset.c);$("meta[name=theme-color]").content=c?"#ffffff":"#0d0d0d"};ver();
tema.addEventListener("click",()=>{raiz.dataset.tema=raiz.dataset.tema==="claro"?"oscuro":"claro";try{localStorage.setItem("tema",raiz.dataset.tema)}catch{}ver();dispatchEvent(new Event("tema"))});
// Menús de WhatsApp
const heroWa=$(".hero .wa");heroWa?.addEventListener("toggle",e=>e.target.open&&e.target.scrollIntoView({block:"nearest"}));
addEventListener("click",e=>all("details.wa[open]").forEach(d=>d.contains(e.target)||(d.open=false)));
addEventListener("keydown",e=>{if(e.key=="Escape")all("details.wa[open]").forEach(d=>{d.open=false;d.firstChild.focus()})});
// Barra fija en celular
const bar=$(".bar"),seen=new Set,hide=new IntersectionObserver(x=>{x.forEach(i=>i.isIntersecting?seen.add(i.target):seen.delete(i.target));bar.classList.toggle("off",seen.size>0)});
if(heroWa)hide.observe(heroWa);hide.observe($("#contacto"));
// Volver arriba
const up=$(".subir"),place=()=>{up.classList.toggle("off",scrollY<innerHeight*.8);up.classList.toggle("pie",$("footer").getBoundingClientRect().top<innerHeight-24)};
addEventListener("scroll",place,{passive:true});addEventListener("resize",place);place();
up.addEventListener("click",()=>{scrollTo({top:0});$(".logo").focus({preventScroll:true})});
// Solo en la portada
// Hoja inferior. Posiciones de scroll: 0 cerrada, 68% asomada, 100% fija arriba
all("[data-hoja]").forEach(b=>{const h=document.getElementById(b.dataset.hoja),alto=()=>h.clientHeight;let t,ocupada=false;
  const cerrar=()=>{if(ocupada)return;ocupada=true;h.classList.add("sale");setTimeout(()=>{h.close();h.classList.remove("sale","fija");ocupada=false},calm.matches?0:270)};
  const medir=()=>h.classList.toggle("fija",h.scrollTop>=alto()-1);
  b.addEventListener("click",()=>{document.documentElement.style.setProperty("--barra",innerWidth-document.documentElement.clientWidth+"px");h.showModal();h.scrollTop=alto()*.68;medir()});
  h.querySelector(".cerrar").addEventListener("click",cerrar);h.addEventListener("click",e=>{if(e.target===h||e.target.className==="aire")cerrar()});
  h.addEventListener("cancel",e=>{e.preventDefault();cerrar()});
  h.addEventListener("scroll",()=>{medir();clearTimeout(t);if(h.scrollTop<alto()*.12){cerrar();return}
    t=setTimeout(()=>{const y=h.scrollTop/alto();if(!h.open||ocupada)return;if(y<.45)cerrar();else if(y<.67)h.scrollTo({top:alto()*.68,behavior:calm.matches?"auto":"smooth"})},140)},{passive:true})});
// Video: vista previa muda al entrar en pantalla; con sonido y controles al pedirlo
const box=$(".promo"),vid=box.querySelector("video"),pz=box.querySelector(".pause");let held=calm.matches;
const label=()=>{const off=vid.paused;pz.classList.toggle("off",off);pz.setAttribute("aria-label",off?pz.dataset.off:pz.dataset.on)};
["play","pause"].forEach(e=>vid.addEventListener(e,label));label();
new IntersectionObserver(e=>{const full=box.classList.contains("on");if(e[0].isIntersecting){if(!held&&!full)vid.play().catch(()=>{})}else vid.pause()},{threshold:.25}).observe(box);
pz.addEventListener("click",()=>{held=!vid.paused;held?vid.pause():vid.play().catch(()=>{})});
box.querySelector(".play").addEventListener("click",()=>{box.classList.add("on");vid.muted=false;vid.loop=false;vid.controls=true;vid.currentTime=0;vid.focus();vid.play().catch(()=>{})});
vid.addEventListener("ended",()=>{box.classList.remove("on");vid.controls=false;vid.muted=true;vid.loop=true;held=true;vid.currentTime=0});
// Esfera 360: meridianos que giran, vistos en perspectiva
const cv=$("#orb"),cx=cv.getContext("2d");let W,H,on=true,rot=.4,last=0;
const draw=()=>{
  const small=W<900,R=small?W*.62:Math.min(W*.47,H*.86),ox=small?W*.86:W*.5+Math.min(W*.5,632)*.86,oy=small?R*.42:H*.5,tilt=.5,ct=Math.cos(tilt),st=Math.sin(tilt),N=small?96:140,M=44;
  cx.clearRect(0,0,W,H);cx.lineWidth=1;
  for(let pass=0;pass<2;pass++){
    cx.strokeStyle=pass?"rgba(10,10,10,.6)":"rgba(10,10,10,.09)";cx.beginPath();
    for(let i=0;i<N;i++){const a=rot+i/N*Math.PI*2+Math.sin(i/N*Math.PI*6)*.12,ca=Math.cos(a),sa=Math.sin(a);let pen=false;
      for(let j=0;j<=M;j++){const p=-Math.PI/2+j/M*Math.PI,r=Math.cos(p),x=r*ca,z0=r*sa,y0=Math.sin(p),y=y0*ct-z0*st,z=y0*st+z0*ct;
        if((z>0)==!!pass){const k=1+z*.12,X=ox+(x*Math.cos(.35)-y*Math.sin(.35))*R*k,Y=oy+(x*Math.sin(.35)+y*Math.cos(.35))*R*k;pen?cx.lineTo(X,Y):cx.moveTo(X,Y);pen=true}else pen=false}}
    cx.stroke()}
};
const size=()=>{const d=Math.min(devicePixelRatio||1,2);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*d;cv.height=H*d;cx.setTransform(d,0,0,d,0,0);draw()};
new ResizeObserver(size).observe(cv);
new IntersectionObserver(e=>{on=e[0].isIntersecting}).observe(cv);
const tick=t=>{if(on&&!calm.matches&&t-last>32){rot+=Math.min(t-last,60)*.00005;last=t;draw()}requestAnimationFrame(tick)};requestAnimationFrame(tick);
}
