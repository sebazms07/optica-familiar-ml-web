# Genera img/pasos/: el estante vacío y tres monturas recortadas desde las fotos de la colección (misma escena).
# Requiere: pip install numpy scipy pillow
import numpy as np, os
from PIL import Image, ImageDraw
from scipy import ndimage as nd
R=os.path.abspath(__file__+'/../../..')+'/';I=R+'img/';O=I+'pasos/'
os.makedirs(O,exist_ok=True)
A=[np.asarray(Image.open(f'{I}reel-{i}-2720.webp').convert('RGB')) for i in range(1,7)]
St=np.stack([a[480:1350] for a in A])
lum=St@np.array([.3,.59,.11],np.float32)
o=np.argsort(lum,0)
# las monturas son más oscuras que la pared: el segundo valor más claro es el fondo
plate=np.take_along_axis(St,o[4][None,...,None],0)[0]
plate=plate.astype(np.float32)
# estante vacío: la mitad izquierda de la escena, sin gafas ni sombra, y su espejo (se repite sin costura)
t=A[0][480:1350,0:700];t=np.concatenate([t,t[:,::-1]],1)
Image.fromarray(t).resize((1400,870),Image.LANCZOS).save(O+'estante.webp',quality=84)
X0,Y0,X1,Y1=700,730,2020,1190;W,H=X1-X0,Y1-Y0
yy,xx=np.mgrid[0:H,0:W]
def soft(m,g):
    v=nd.gaussian_filter(np.pad(m,60).astype(np.float32),g)[60:-60,60:-60];return np.clip((v-.5)*g*2.2+.5,0,1)
def cut(i,name):
    im=A[i-1][Y0:Y1,X0:X1];d=np.abs(im.astype(np.float32)-plate[Y0-480:Y1-480,X0:X1]).max(2);d=nd.gaussian_filter(d,1)
    fr=nd.binary_closing(np.pad(d>34,20),iterations=2)[20:-20,20:-20]
    S=nd.binary_fill_holes(nd.binary_closing(np.pad(d>34,20),iterations=5)[20:-20,20:-20]);M=np.zeros((H,W),bool)
    for cx,sg in ((340,-1),(980,1)):
        cy=230;th=np.linspace(0,2*np.pi,720,endpoint=False);r=np.arange(60,340.);rad=np.full(720,np.nan)
        for k,a in enumerate(th):
            y,x=cy+r*np.sin(a),cx+r*np.cos(a);hit=nd.map_coordinates(d,[y,x],order=1,mode='constant')>48
            side=np.cos(a)*sg
            if side>.42:                       # lado de la varilla: se entra desde afuera
                out=np.flatnonzero(nd.map_coordinates(S.astype(float),[y,x],order=1)>.5)
                if not len(out):continue
                j=out[-1]-14
                while j>0 and hit[max(0,j-24):j+1].any():j-=1
                yo=r[j]*np.sin(a)
                if -120<yo<0 or r[j]<150:continue  # unión de la varilla con el aro: se interpola
                rad[k]=r[j]
            else:
                run=nd.uniform_filter1d(hit.astype(float),11,origin=-5)>.95
                if run.any():rad[k]=r[np.argmax(run)]
        ok=~np.isnan(rad);T,Q=th[ok],rad[ok]
        g=np.interp(th,np.r_[T-2*np.pi,T,T+2*np.pi],np.tile(Q,3));g=nd.gaussian_filter1d(nd.median_filter(g,41,mode='wrap'),7,mode='wrap')
        p=Image.new('L',(W,H));ImageDraw.Draw(p).polygon([(cx+q*np.cos(a),cy+q*np.sin(a)) for a,q in zip(th,g)],fill=255);M|=np.asarray(p)>127
    S=nd.binary_opening(S|M,structure=np.hypot(*np.mgrid[-10:11,-10:11])<=10)
    # sombra de contacto: por debajo del aro
    for c in (335,985):S&=~((np.abs(xx-c)<130)&(yy>BOT-((xx-c)**2)/1200.))
    al=soft(nd.binary_erosion(S,iterations=2),2)*(1-soft(M,3))
    core=nd.binary_erosion(al>.9,iterations=3);ix=nd.distance_transform_edt(~core,return_distances=False,return_indices=True)
    rgb=np.where(core[...,None],im,im[ix[0],ix[1]])
    Image.fromarray(np.dstack([rgb,(al*255)]).astype(np.uint8),'RGBA').resize((W//2,H//2),Image.LANCZOS).save(O+name+'.webp',quality=88)
BOT=441
for i,n in ((1,'negro'),(2,'havana'),(6,'miel')):cut(i,n)
# muestras de carey para el selector: el tramo del aro superior con más veta
def veta(i,name):
    im=Image.open(O+name+'.webp');a=np.asarray(im).astype(float);best=(0,)
    for y in range(6,40):
        for x in range(120,540,2):
            p=a[y:y+9,x:x+9]
            if p[...,3].min()<235:continue
            v=p[...,:3].std((0,1)).sum()+.25*p[...,0].mean()
            if v>best[0]:best=(v,x,y)
    _,x,y=best;X,Y=X0+2*x,Y0+2*y
    Image.fromarray(A[i-1][Y:Y+18,X:X+18]).resize((96,96),Image.LANCZOS).save(O+'veta-'+name+'.webp',quality=88)
for i,n in ((2,'havana'),(6,'miel')):veta(i,n)
