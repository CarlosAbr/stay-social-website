# Iconos propios: mismo trazo, animados con CSS (ver "Iconos" en site.css)
def _b(c,p): return f'<span class="ib"><svg class="{c}" viewBox="0 0 48 48" aria-hidden="true">{p}</svg></span>'
BIG={
'trabajo':_b('i360','<g class="cor"><path d="M5 13V5h8"/><path d="M35 5h8v8"/><path d="M43 35v8h-8"/><path d="M13 43H5v-8"/></g><circle cx="24" cy="24" r="13"/><ellipse cx="24" cy="24" rx="13" ry="4.500"/><ellipse class="mer" cx="24" cy="24" rx="13" ry="13"/><ellipse class="mer m2" cx="24" cy="24" rx="13" ry="13"/>'),
'digital':_b('idig','<rect x="4" y="7" width="34" height="28" rx="3"/><path d="M4 14h34M8.500 10.500h.01M12.500 10.500h.01"/><path class="b1" d="M11 30V22"/><path class="b2" d="M17 30V18"/><path class="b3" d="M23 30V24"/><g class="cel"><rect class="cf" x="28" y="19" width="15" height="24" rx="3"/><path class="li" d="M32 25.500h7"/><path class="li l2" d="M32 30h7"/><circle class="bt" cx="35.500" cy="37" r="1.800"/></g>')}
_t={
'llave':'<g class="gi"><circle cx="8" cy="12" r="4"/><path d="M12 12h9v4M17 12v3"/></g>',
'cama':'<path d="M3 19V9M3 16h18v3M21 16v-2a3 3 0 0 0-3-3h-7v5"/><circle cx="7" cy="12.500" r="1.700"/><path class="zz" d="M15 4h4l-4 4h4"/>',
'cabana':'<path d="M3 20 12 5l9 15zM9.500 20l2.500-5 2.500 5"/><path class="hu" d="M19 9c-1.500-1.500 1.500-2.500 0-4.500"/>',
'edificio':'<path d="M5 21V3h14v18M3 21h18M10.500 21v-4h3v4"/><path class="v1" d="M9 7h.01"/><path class="v2" d="M15 7h.01"/><path class="v3" d="M9 12h.01"/><path class="v1" d="M15 12h.01"/>',
'plataforma':'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 8.500h18"/><path class="b1" d="M8 17v-3"/><path class="b2" d="M12 17v-5"/><path class="b3" d="M16 17v-2"/>',
'app':'<rect x="6" y="2.500" width="12" height="19" rx="2.500"/><path class="pu" pathLength="1" d="M8.500 12.500h1.800l1.400-3 1.700 5.500 1.200-2.500h1"/>'}
SM={k:f'<svg class="it t-{k}" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true">{v}</svg>' for k,v in _t.items()}
TAP='<svg viewBox="0 0 20 20" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.500" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><g class="tap"><path d="M8 11V4.500a1.500 1.500 0 0 1 3 0V9l4 .9a2 2 0 0 1 1.500 2.200l-.6 3.400a3 3 0 0 1-3 2.500h-2.200a3 3 0 0 1-2.400-1.200L4.500 12.600a1.400 1.400 0 0 1 2.100-1.800z"/></g></svg>'
