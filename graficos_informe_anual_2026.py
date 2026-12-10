"""Figuras del Informe anual de gestión 2026
Maestría en Desarrollo Local, mención Proyectos de Economía Social y Solidaria
Facultad de Posgrado, Universidad Técnica del Norte (Ibarra, Ecuador)
Informe: GAC-FP-DLP-L-2026-0001-INF. Corte de datos: 10 de diciembre de 2026.

Autor: Ing. Mario Leguisamo, M.Sc, coordinador de la maestría.
Lenguaje: Python (biblioteca matplotlib). No requiere R.
Uso:   python graficos_informe_anual_2026.py   (crea la carpeta "figuras" con diez PNG)

Paleta institucional: rojo UTN #da1a25, blanco y grises. Las barras usan un tema
tipo ggplot2 (panel gris, cuadrícula blanca) y los pictogramas dibujan una figura
por persona u organización. Los datos son totales agregados: el script no contiene
datos personales de maestrantes.
"""
import os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, PathPatch
from matplotlib.path import Path
R='#da1a25'; G1='#4d4d4d'; G2='#8c8c8c'; G3='#c2c2c2'; INK='#1a1a1a'; SUB='#555555'; GRID='#e7e7e7'
plt.rcParams.update({'font.family':'Liberation Sans','font.size':9.5,'axes.edgecolor':'#c2c2c2','axes.linewidth':0.8,'text.color':INK,'axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK})
W=5.2
ORDEN={1:1,2:2,6:3,10:4,8:5,11:6,3:7,4:8,5:9}   # bloque del script -> número de figura en el informe
NOMBRE={1: 'indicadores_clave', 2: 'maestrantes_por_cohorte', 3: 'modulos_por_docente', 4: 'admitidos_y_matriculados', 5: 'calificaciones_examen_complexivo', 6: 'estudios_de_caso', 7: 'maestrantes_por_sexo', 8: 'maestrantes_por_edad', 9: 'maestrantes_por_provincia'}
os.makedirs('figuras',exist_ok=True)
def save(fig,n):
    k=ORDEN[n]; fig.savefig('figuras/figura_%d_%s.png'%(k,NOMBRE[k]),dpi=340,facecolor='white'); plt.close(fig)
def person(ax,x,y,c,s=1.0):
    ax.add_patch(Circle((x,y+0.62*s),0.2*s,color=c,lw=0)); w=0.3*s
    verts=[(x-w,y),(x-w,y+0.2*s),(x-w,y+0.46*s),(x+w,y+0.46*s),(x+w,y+0.2*s),(x+w,y),(x-w,y)]
    ax.add_patch(PathPatch(Path(verts,[Path.MOVETO,Path.LINETO,Path.CURVE4,Path.CURVE4,Path.CURVE4,Path.LINETO,Path.CLOSEPOLY]),color=c,lw=0))
def fmt(v,d=1): return ('%.*f'%(d,v)).replace('.',',')
def clean(ax,keep='bottom'):
    for s in ['top','right','left','bottom']:
        if s!=keep: ax.spines[s].set_visible(False)
    ax.tick_params(length=0); ax.set_axisbelow(True)
DG=G1
def gg(ax,axis='y'):
    ax.set_facecolor('#ebebeb')
    for sp in ax.spines.values(): sp.set_visible(False)
    from matplotlib.ticker import AutoMinorLocator
    ax.minorticks_on(); ax.xaxis.set_minor_locator(AutoMinorLocator(2)); ax.yaxis.set_minor_locator(AutoMinorLocator(2)); ax.grid(True,which='major',color='white',lw=1.1); ax.grid(True,which='minor',color='white',lw=0.5)
    if axis=='y': ax.xaxis.grid(False,which='both'); ax.tick_params(axis='x',which='minor',bottom=False)
    else: ax.yaxis.grid(False,which='both'); ax.tick_params(axis='y',which='minor',left=False)
    ax.tick_params(which='both',length=0,colors='#333333'); ax.set_axisbelow(True)
def leg(fig,items,y,x0=None):
    """Leyenda horizontal centrada: cuadro de color + texto."""
    r=fig.canvas.get_renderer(); fw=fig.bbox.width; sq=0.016; pad=0.008; sep=0.045
    ts=[fig.text(0,y,t,fontsize=9,va='center') for _,t in items]
    ws=[t.get_window_extent(r).width/fw for t in ts]
    x=0.5-(sum(ws)+len(items)*(sq+pad)+(len(items)-1)*sep)/2
    h=sq*fig.bbox.width/fig.bbox.height
    for (c,_),t,w in zip(items,ts,ws):
        fig.patches.append(plt.Rectangle((x,y-h/2),sq,h,transform=fig.transFigure,fc=c,ec='none'))
        t.set_x(x+sq+pad); x+=sq+pad+w+sep

# Figura 1. Indicadores clave
H=1.95; fig=plt.figure(figsize=(W,H)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,4); ax.set_ylim(0,2); ax.axis('off')
K=[('3','cohortes\ncon módulos','VII, VIII y IX',R),('22','módulos\nregistrados','en tres ciclos',G1),('41','maestrantes\nen tres cohortes','VII: 14 · VIII: 18 · IX: 9',G1),('11','docentes','4 internos y 7 externos',G1),
   ('17','graduados\nen 2026','con acta registrada',R),('1','proyecto de\nvinculación','20 directos y 100 indirectos',G1),('39,7','años de\nedad promedio','rango de 23 a 69 años',G1),('13','provincias\nde procedencia','53,3 % de la Zona 1',G1)]
for i,(v,l,s,c) in enumerate(K):
    x=i%4; y=1-i//4
    ax.add_patch(FancyBboxPatch((x+0.05,y+0.06),0.90,0.88,boxstyle='round,pad=0,rounding_size=0.05',fc=c,ec=c,lw=1.7))
    ax.text(x+0.5,y+0.75,v,ha='center',va='center',fontsize=19,fontweight='bold',color='white')
    ax.text(x+0.5,y+0.43,l,ha='center',va='center',fontsize=8.6,fontweight='bold',linespacing=1.1,color='white')
    ax.text(x+0.5,y+0.16,s,ha='center',va='center',fontsize=7.4 if len(s)<=24 else 6.6,color='white',alpha=0.92)
save(fig,1)

# Figura 2. Maestrantes matriculados por cohorte (pictograma)
H=1.75; fig=plt.figure(figsize=(W,H)); aw,ah=0.98,0.96; ax=fig.add_axes([0.01,0.02,aw,ah]); xs=22.8; ys=xs*(ah*H)/(aw*W); ax.set_xlim(-4.4,18.4); ax.set_ylim(0,ys); ax.axis('off')
gap=(ys-0.4)/3
for r,(lab,n,c) in enumerate([('VII cohorte',14,G2),('VIII cohorte',18,G1),('IX cohorte',9,R)]):
    y=ys-0.15-(r+1)*gap+0.25
    ax.text(-4.3,y+1.08,lab,fontsize=9,color=SUB,va='center'); ax.text(-4.3,y+0.33,str(n),fontsize=15,fontweight='bold',va='center')
    for k in range(n): person(ax,k+0.5,y,c,1.45)
save(fig,2)

# Figura 7. Maestrantes por sexo (pictograma)
H=1.95; fig=plt.figure(figsize=(W,H)); aw,ah=0.98,0.80; ax=fig.add_axes([0.01,0.19,aw,ah]); xs=20.4; ys=xs*(ah*H)/(aw*W); ax.set_xlim(-0.2,20.2); ax.set_ylim(0,ys); ax.axis('off')
gap=ys/3
for k in range(60): person(ax,(k%20)+0.5,ys-(k//20+1)*gap+0.15,R if k<34 else G1,1.3)
leg(fig,[(R,'Mujeres: 34 (56,7 %)'),(G1,'Hombres: 26 (43,3 %)')],0.08,0.20)
save(fig,3)

# Figura 8. Maestrantes por rango de edad
fig=plt.figure(figsize=(W,2.95)); ax=fig.add_axes([0.10,0.12,0.88,0.77])
lab=['Menos\nde 30','30 a 34','35 a 39','40 a 44','45 a 49','50 o más']; v=[8,13,12,7,11,9]
bars=ax.bar(range(6),v,width=0.7,color=[DG,R,R,R,DG,DG])
for b,x in zip(bars,v): ax.text(b.get_x()+b.get_width()/2,x+0.3,'%d (%s %%)'%(x,fmt(x/60*100)),ha='center',fontsize=8.6,fontweight='bold')
ax.set_xticks(range(6)); ax.set_xticklabels(lab); ax.set_ylim(0,15.8); ax.set_yticks([0,5,10,15]); gg(ax)
ax.set_ylabel('Número de maestrantes'); ax.set_xlabel('Rango de edad (años)')
leg(fig,[(R,'De 30 a 44 años: 32 maestrantes'),(DG,'Otras edades: 28')],0.955,0.10)
save(fig,4)

# Figura 9. Maestrantes por provincia
fig=plt.figure(figsize=(W,3.7)); ax=fig.add_axes([0.20,0.12,0.77,0.80])
P=[('Imbabura',19),('Pichincha',11),('Carchi',10),('Cotopaxi',3),('Esmeraldas',3),('Loja',3),('Azuay',2),('Chimborazo',2),('El Oro',2),('Tungurahua',2),('Guayas',1),('Manabí',1),('Pastaza',1)]
Z={'Imbabura','Carchi','Esmeraldas'}; names=[p for p,_ in P][::-1]; vals=[n for _,n in P][::-1]
ax.barh(names,vals,height=0.66,color=[R if n in Z else DG for n in names])
for i,x in enumerate(vals): ax.text(x+0.3,i,'%d (%s %%)'%(x,fmt(x/60*100)),va='center',fontsize=8.6)
ax.set_xlim(0,23.5); ax.set_xticks([0,5,10,15,20]); gg(ax,'x'); ax.set_xlabel('Número de maestrantes')
leg(fig,[(R,'Zona 1: 32 maestrantes'),(DG,'Otras provincias: 28')],0.96,0.20)
save(fig,5)

# Figura 3. Módulos por docente
fig=plt.figure(figsize=(W,3.2)); ax=fig.add_axes([0.44,0.14,0.53,0.76])
D=[('Leguisamo Guevara Mario Renato',5,1),('Aguirre Montealegre Luis Alfonso',3,0),('Aguirre Mejía Patricia Marlene',2,1),('Andrade Ruiz Wilian Patricio',2,0),('Beltrán del Hierro Daniel Mauricio',2,0),('Mora López Ximena Piedad',2,0),('Ponce León Ximena Mercedes',2,0),('Moncada Rangel José Alí',1,1),('Reyes Guzmán Alejandro',1,1),('Guerrero Marín Gustavo Adolfo',1,0),('Silva Delgado Jorge Patricio',1,0)][::-1]
ax.barh([d[0] for d in D],[d[1] for d in D],height=0.66,color=[R if d[2] else DG for d in D])
for i,d in enumerate(D): ax.text(d[1]+0.08,i,str(d[1]),va='center',fontsize=9,fontweight='bold')
ax.set_xlim(0,5.7); ax.set_xticks(range(6)); gg(ax,'x'); ax.tick_params(axis='y',labelsize=8.4); ax.set_xlabel('Número de módulos')
leg(fig,[(R,'Docentes internos: 4'),(DG,'Docentes externos: 7')],0.955,0.30)
save(fig,6)

# Figura 5. Calificaciones del examen complexivo, VI cohorte
fig=plt.figure(figsize=(W,2.15)); ax=fig.add_axes([0.33,0.20,0.63,0.76])
C=[('Nota final',7.30,8.83,9.85),('Examen práctico (60 %)',6.50,8.81,9.88),('Examen teórico (40 %)',7.00,8.88,9.80)]
for i,(n,mn,av,mx) in enumerate(C):
    ax.plot([mn,mx],[i,i],color=G2,lw=8,solid_capstyle='round',zorder=2); ax.scatter([av],[i],s=120,color=R,zorder=3,edgecolor='white',linewidth=1.5)
    ax.text(mn-0.09,i,fmt(mn,2),ha='right',va='center',fontsize=8.6); ax.text(mx+0.09,i,fmt(mx,2),ha='left',va='center',fontsize=8.6)
    ax.text(av,i+0.27,fmt(av,2),ha='center',va='bottom',fontsize=10,fontweight='bold',color=R)
ax.set_yticks(range(3)); ax.set_yticklabels([c[0] for c in C]); ax.set_xlim(5.8,10.5); ax.set_ylim(-0.5,2.75); ax.set_xticks([6,7,8,9,10]); gg(ax,'x'); ax.set_xlabel('Calificación (sobre 10 puntos)')
save(fig,8)
# Figura 4. Admitidos y matriculados en las convocatorias de 2026, por cohorte (pictograma)
H=2.3; fig=plt.figure(figsize=(W,H)); aw,ah=0.98,0.86; ax=fig.add_axes([0.01,0.13,aw,ah]); xs=31.0; ys=xs*(ah*H)/(aw*W); ax.set_xlim(-6.6,24.4); ax.set_ylim(0,ys); ax.axis('off')
# un bloque por cohorte: título arriba y, debajo, las dos filas juntas (admitidos y matriculados)
blk=ys/2
for b,(coh,adm,mat) in enumerate([('VIII cohorte',24,18),('IX cohorte',14,9)]):
    top=ys-b*blk
    ax.text(-6.5,top-0.75,coh,fontsize=10.5,fontweight='bold',va='center')
    ax.plot([-6.5,24.3],[top-1.35,top-1.35],color=G3,lw=0.8)
    for r,(lab,n,c) in enumerate([('Admitidos',adm,DG),('Matriculados',mat,R)]):
        y=top-2.75-r*1.25
        ax.text(-6.5,y+0.42,'%s: %d'%(lab,n),fontsize=9,color=INK,va='center',ha='left')
        for k in range(n): person(ax,k+0.5,y,c,1.15)
leg(fig,[(DG,'Postulantes admitidos: 38'),(R,'Maestrantes matriculados: 27')],0.06,0.20)
save(fig,10)

# Figura 6. Estudios de caso del examen complexivo (matriz de círculos)
H=1.45; fig=plt.figure(figsize=(W,H)); aw,ah=0.60,0.74; ax=fig.add_axes([0.20,0.24,aw,ah]); xs=20.0; ys=xs*(ah*H)/(aw*W); ax.set_xlim(0,20); ax.set_ylim(0,ys); ax.axis('off')
gap=ys/4
for k in range(79): ax.add_patch(Circle(((k%20)+0.5,ys-(k//20+0.5)*gap),0.43,color=R if k<43 else DG,lw=0))
leg(fig,[(R,'Imbabura: 43 organizaciones'),(DG,'Otras nueve provincias: 36')],0.10,0.16)
save(fig,11)

print('Listo: 9 figuras en la carpeta figuras/')
