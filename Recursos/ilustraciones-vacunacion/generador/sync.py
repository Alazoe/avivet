"""Sincroniza out/*.svg → galería, guía y bloque (reemplaza por <title>)."""
import re, os
SRC=os.path.dirname(os.path.abspath(__file__))+'/out/'
REPO=os.path.expanduser('~/avivet-repo/')
G=REPO+'Recursos/ilustraciones-vacunacion/spray/'
MAP={'s02-jaula-todos-los-niveles':'14-jaula-la-nube-debe-llegar-a-todos-los-niveles','s03-jaula-cada-pasillo':'15-jaula-cada-pasillo-es-un-recorrido',
 's04-freerange-antes-de-abrir':'16-free-range-vacunar-antes-de-abrir-las-trampillas','s05-freerange-aplicar-y-arrear':'17-free-range-aplicar-con-todo-cerrado-y-arrear',
 's06-freerange-abrir-despues':'18-free-range-abrir-diez-minutos-despues','s07-traspatio-gallinero-cerrado':'19-traspatio-spray-en-el-gallinero-cerrado',
 's08-traspatio-gota-ocular':'20-traspatio-gota-ocular-ave-por-ave','i1-preparar':'21-icono-dia-anterior-preparar','i2-mezclar':'22-icono-hora-cero-mezclar',
 'i3-aplicar':'23-icono-aplicar-antes-de-una-hora','i4-reposo':'24-icono-diez-minutos-de-reposo','i5-registrar':'25-icono-registrar-y-limpiar','i6-validar':'26-icono-validar-en-laboratorio'}
docs={p:open(REPO+p,encoding='utf-8').read() for p in ['vacunacion-spray/index.html','Recursos/ilustraciones-vacunacion/bloques/spray.html']}
for src,dst in MAP.items():
    old=open(G+dst+'.svg',encoding='utf-8').read()
    tit=re.search(r'<title>(.*?)</title>',old).group(1)
    new=open(SRC+src+'.svg',encoding='utf-8').read()
    new=re.sub(r'<title>.*?</title>',f'<title>{tit}</title>',new); new=re.sub(r'aria-label="[^"]*"',f'aria-label="{tit}"',new,count=1)
    open(G+dst+'.svg','w',encoding='utf-8').write(new)
    body=re.search(r'<title>.*</svg>',new,re.S).group(0)
    for p in docs:
        docs[p],n=re.subn(r'(<svg [^>]*>)<title>'+re.escape(tit)+r'</title>.*?</svg>',lambda m:m.group(1)+body,docs[p],flags=re.S)
for p,t in docs.items(): open(REPO+p,'w',encoding='utf-8').write(t)
print('sync ok')
