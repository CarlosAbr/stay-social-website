# Proyectos ficticios para probar cómo se ve la hoja con más contenido.
# Solo salen con PRUEBA=1; el sitio público nunca los muestra.
L=[('tel','App de reservas','Reservation app','Hotel','Hotel'),('panel','Portal de rentas','Rental portal','Inmobiliaria','Real estate'),
('web','Tienda en línea','Online store','Moda','Fashion'),('panel','Panel de ventas','Sales dashboard','Comercio','Retail'),
('tel','Citas en línea','Online booking','Clínica','Clinic'),('web','Menú digital','Digital menu','Restaurante','Restaurant'),('panel','Control de inventario','Inventory control','Almacén','Warehouse'),
('tel','Rutas de entrega','Delivery routes','Logística','Logistics'),('web','Cursos en línea','Online courses','Educación','Education'),('tel','Club de lealtad','Loyalty club','Cafetería','Coffee shop')]
def r(x,y,w,h,f='#d9d9d9',k=2): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{k}" fill="{f}"/>'
def mock(t,i):
    bg=('#ededed','#dedede','#2b2b2b')[i%3]; o=r(0,0,320,200,bg,0)
    if t=='tel':
        for n,x in enumerate((84,170)):
            y=26+n*20; o+=r(x-4,y-4,74,190,'#0a0a0a',11)+r(x,y,66,190,'#fff',8)+r(x+8,y+12,30,5,'#0a0a0a')
            o+=(r(x+8,y+24,50,44,'#c4c4c4',4)+''.join(r(x+8,y+76+k*16,50,11,'#ededed',3) for k in range(4)) if (n+i)%2 else ''.join(r(x+8+(k%2)*26,y+24+(k//2)*28,24,24,('#0a0a0a' if k==i%4 else '#dcdcdc'),4) for k in range(6))+r(x+8,y+112,50,12,'#0a0a0a',4))
    elif t=='panel':
        o+=r(34,26,252,190,'#fff',6)+r(34,26,52,190,'#0a0a0a',6)+''.join(r(42,40+k*14,(28,34,24,30,26)[k],4,'#fff' if k==i%5 else '#6b6b6b') for k in range(5))
        o+=''.join(r(98+k*60,38,52,26,'#f0f0f0',4)+r(104+k*60,45,22,5,'#0a0a0a') for k in range(3))
        h=[(22,38,30,52,44,62,48),(60,48,52,36,30,24,18),(30,30,46,40,58,50,66)][i%3]; o+=''.join(r(100+k*25,146-v,16,v,'#0a0a0a' if k==5 else '#c4c4c4') for k,v in enumerate(h))+''.join(r(98,158+k*13,172,6,'#ededed') for k in range(4))
    else:
        o+=r(34,26,252,190,'#fff',6)+''.join(f'<circle cx="{44+k*8}" cy="36" r="2.200" fill="#bdbdbd"/>' for k in range(3))+r(34,45,252,1,'#e3e3e3',0)
        o+=r(46,56,228,54,'#0a0a0a' if i%2 else '#cfcfcf',4)+r(58,70,74,7,'#fff')+r(58,82,50,5,'#fff')+''.join(r(46+k*78,120,72,48,('#d9d9d9','#c4c4c4','#e6e6e6')[(k+i)%3],4)+r(46+k*78,174,40,5,'#0a0a0a') for k in range(3))
    return f'<svg viewBox="0 0 320 200" aria-hidden="true">{o}</svg>'
