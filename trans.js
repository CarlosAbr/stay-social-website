// Transición entre la portada y los proyectos: la tarjeta se convierte en la página
{
const calm=matchMedia("(prefers-reduced-motion:reduce)"),slug=u=>((u||"").match(/(sequire|everbetterme)(?:-en)?(?:\.html)?(?:[?#]|$)/)||[])[1],q=s=>document.querySelector(s);
const keep=(k,v)=>{try{if(v===undefined){const x=sessionStorage.getItem(k);sessionStorage.removeItem(k);return x}sessionStorage.setItem(k,v)}catch{}};
let next="";
const near=e=>{const r=e.getBoundingClientRect();return r.width&&r.bottom>-innerHeight*.2&&r.top<innerHeight*1.4};
// Piezas que viajan de una página a otra. "k" es el proyecto del otro lado
const parts=k=>{const hero=q(".phero");
 if(hero){const n=q(".nxt a");if(k&&k!==slug(location.href))return n&&near(n)?[[n.querySelector("b"),"pj-title"]]:[];return[[hero.querySelector("h1 b"),"pj-title"],[hero.querySelector(".dmf"),"pj-panel"],[hero.querySelector(".win,.phone"),"pj-demo"]]}
 const a=k&&[...document.querySelectorAll(".duo h3 a")].find(a=>slug(a.href)===k),c=a?.closest("li");return c?[[a,"pj-title"],[c,"pj-panel"],[c.querySelector(".win,.phone"),"pj-demo"]]:[]};
const name=(list,vt,all)=>{const on=list.filter(([e])=>e&&(all||near(e)));on.forEach(([e,n])=>e.style.viewTransitionName=n);const off=()=>on.forEach(([e])=>e.style.viewTransitionName="");vt.finished.then(off,off)};
addEventListener("click",e=>{const a=e.target.closest?.("a[href]");if(!a||a.target||a.origin!==location.origin)return;next=a.href;if(slug(next)||slug(location.href))keep("pj",slug(location.href)||"home")},true);
addEventListener("pageswap",e=>{if(e.viewTransition)name(parts(slug(e.activation?.entry?.url||next)),e.viewTransition)});
let shown=false;
const enter=()=>{if(shown)return;shown=true;if(!calm.matches&&q(".phero"))document.documentElement.classList.add("entra")};
addEventListener("pagereveal",e=>{const from=keep("pj");if(!e.viewTransition){if(from)enter();return}
 shown=true;const k=slug(self.navigation?.activation?.from?.url||document.referrer)||(from!=="home"&&from)||"";
 if(!q(".phero")&&k)[...document.querySelectorAll(".duo [data-dm]")].forEach(d=>d.dispatchEvent(new Event("montar")));
 // Al regresar, el navegador todavía no baja a la sección: se hace aquí para que las piezas lleguen a su sitio
 const back=!q(".phero")&&k;if(back&&location.hash)document.getElementById(location.hash.slice(1))?.scrollIntoView({behavior:"instant"});
 // Al avanzar de un proyecto a otro, el título llega solo; el resto entra con la página
 const p=parts(q(".phero")?"":k);name(q(".phero")&&k&&k!==slug(location.href)?p.slice(0,1):p,e.viewTransition,back)});
// Navegadores sin transiciones entre páginas: entrada sencilla
if(!("onpagereveal"in self))addEventListener("DOMContentLoaded",()=>{if(keep("pj"))enter()});
// Adelanta la descarga al acercarse a una tarjeta
addEventListener("pointerover",e=>{const a=e.target.closest?.(".duo>li")?.querySelector("h3 a")||e.target.closest?.(".nxt a");if(!a||a.dataset.pre)return;a.dataset.pre=1;[a.href,slug(a.href)==="everbetterme"&&"img/app/21.webp"].forEach(h=>{if(h){const l=document.createElement("link");l.rel="prefetch";l.href=h;document.head.append(l)}})});
}
