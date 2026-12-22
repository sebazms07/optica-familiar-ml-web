# Genera img/foco/ (montura, lente, desenfoques y mapa de profundidad) desde img/reel-1-2720.webp e img/tienda-2720.webp.
# Requiere: pip install numpy scipy pillow. Uso: python3 docs/herramientas/portada-recursos.py
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from scipy.interpolate import PchipInterpolator
R=__import__('os').path.abspath(__file__+'/../../..')+'/';I=R+'img/';O=I+'foco/'
import os;os.makedirs(O,exist_ok=True)
# --- gafas
X0,Y0,X1,Y1=700,730,2020,1190
im=Image.open(I+'reel-1-2720.webp').convert('RGB').crop((X0,Y0,X1,Y1));a=np.asarray(im).astype(np.float32)/255
L=a@np.array([.3,.59,.11],np.float32)
H,W=L.shape
ox,oy=620-X0,650-Y0 # g1 -> crop
def lens(cx,cy,manual):
    cx+=ox;cy+=oy
    th=np.linspace(-np.pi,np.pi,720,endpoint=False);rad=np.zeros(720)
    sm=nd.gaussian_filter(L,1)
    for i,t in enumerate(th):
        r=np.arange(60,330.);v=nd.map_coordinates(sm,[cy+r*np.sin(t),cx+r*np.cos(t)],order=1,mode='nearest')
        k=np.argmax(v<.42);rad[i]=r[k] if v[k]<.42 else np.nan
    mt=[];mr=[]
    for x,y in manual:
        x+=ox;y+=oy;mt.append(np.arctan2(y-cy,x-cx)%(2*np.pi));mr.append(np.hypot(x-cx,y-cy))
    lo,hi=min(mt),max(mt)
    if hi-lo>np.pi: # cruza 0
        mt=[m-2*np.pi if m>np.pi else m for m in mt];lo,hi=min(mt),max(mt)
    out=[(t%(2*np.pi)) for t in th]
    def inr(t):return lo<=t<=hi or lo<=t-2*np.pi<=hi
    P=[(t,r) for t,r in zip(out,rad) if not inr(t) and r==r]
    P=[(t,r) for t,r in P]+[(m%(2*np.pi),r) for m,r in zip(mt,mr)]
    P.sort();T=np.array([p[0] for p in P]);Rr=np.array([p[1] for p in P])
    T,ix=np.unique(T,return_index=True);Rr=Rr[ix]
    T=np.r_[T-2*np.pi,T,T+2*np.pi];Rr=np.r_[Rr,Rr,Rr]
    g=np.linspace(0,2*np.pi,1440,endpoint=False);f=PchipInterpolator(T,Rr)(g)
    f=nd.median_filter(f,25,mode='wrap');f=nd.gaussian_filter1d(f,9,mode='wrap')
    m=Image.new('L',(W*2,H*2));ImageDraw.Draw(m).polygon([((cx+r*np.cos(t))*2,(cy+r*np.sin(t))*2) for t,r in zip(g,f)],fill=255)
    return np.asarray(m.resize((W,H),Image.LANCZOS)).astype(np.float32)/255
ml=[(330,135),(290,141),(260,153),(236,176),(216,200),(205,232),(203,262),(206,300),(214,345),(228,395),(250,436),(280,465),(312,483),(345,491)]
mr=[(1150,135),(1187,141),(1214,153),(1240,175),(1262,200),(1275,232),(1279,262),(1278,300),(1270,350),(1256,395),(1232,438),(1202,466),(1170,484),(1137,491)]
A=lens(420,315,ml);B=lens(1060,315,mr);M=np.maximum(A,B)
key=np.clip((.50-L)/(.22),0,1)
frame=key*(1-M)
lab,n=nd.label(frame>.5);sz=nd.sum(frame>.5,lab,range(1,n+1));big=1+int(np.argmax(sz))
near=nd.binary_dilation(lab==big,iterations=3);frame=frame*near
# aro interior: cualquier pixel entre lente y montura es montura
ring=nd.binary_dilation(M>.02,iterations=5)&(M<.98);frame=np.where(ring,np.maximum(frame,1-M),frame)
disc=lambda r:np.hypot(*np.mgrid[-r:r+1,-r:r+1])<=r
def soft(m,sg):
    g=nd.gaussian_filter(np.pad(m,80).astype(np.float32),sg)[80:-80,80:-80];return np.clip((g-.5)*sg*2.2+.5,0,1)
def clos(m,r):
    p=np.pad(m,r+5);o=nd.distance_transform_edt(~p)<=r;return (nd.distance_transform_edt(o)>r)[r+5:-r-5,r+5:-r-5]
M=np.maximum(soft(clos(A>.5,70),4),soft(clos(B>.5,70),4))
S=nd.binary_fill_holes((frame>.5)|(M>.5)|((np.maximum(A,B)>.02)))
S=clos(S,3);S=nd.distance_transform_edt(nd.distance_transform_edt(S)<=9)<=0 if False else nd.binary_opening(S,structure=disc(11))
yy,xx=np.mgrid[0:H,0:W]
for c in (328,1000):
    S&=~((np.abs(xx-c)<100)&(yy>440.5-((xx-c)**2)/1500.))
S=soft(S,2.2)
frame=S*(1-M)
solid=(frame>.97)&(L<.36)
idx=nd.distance_transform_edt(~solid,return_distances=False,return_indices=True)
rgb=a[idx[0],idx[1]]
bl=np.dstack([nd.gaussian_filter(rgb[...,c],5) for c in range(3)]);wt=nd.gaussian_filter(np.clip((nd.distance_transform_edt(solid)-2)/7,0,1),1.5)[...,None];rgb=rgb*wt+np.minimum(bl*.8,.15)*(1-wt)
Image.fromarray((np.dstack([rgb,frame])*255).astype(np.uint8),'RGBA').save(O+'montura.webp',quality=90,alpha_quality=95)
d=nd.distance_transform_edt(M>.5)/200
Image.fromarray((np.dstack([M,np.clip(d,0,1),M*0])*255).astype(np.uint8)).resize((W//2,H//2),Image.LANCZOS).save(O+'lente.webp',quality=92)
bg=Image.new('RGB',(W,H),(200,120,60));bg.paste(Image.fromarray((rgb*255).astype(np.uint8)),mask=Image.fromarray((frame*255).astype(np.uint8)))
bg=np.asarray(bg).copy();bg[M>.5]=(120,200,230)
# --- tienda: desenfoque de disco en luz lineal, luces realzadas
t=Image.open(I+'tienda-2720.webp').convert('RGB')
for nme,w,rad in (('tienda-b1',1200,7),('tienda-b2',960,19)):
    s=np.asarray(t.resize((w,w*9//16),Image.LANCZOS)).astype(np.float32)/255
    lin=s**2.2;lu=lin.max(2,keepdims=True);lin*=1+(5 if rad<10 else 2.2)*np.clip((lu-.8)/.2,0,1)**2
    y,x=np.mgrid[-rad:rad+1,-rad:rad+1];k=(x*x+y*y<=rad*rad+.5*rad).astype(np.float32);k/=k.sum()
    from scipy.signal import fftconvolve
    p=np.pad(lin,((rad,rad),(rad,rad),(0,0)),'edge')
    o=np.dstack([fftconvolve(p[...,c],k,'valid') for c in range(3)])
    o=np.dstack([nd.gaussian_filter(o[...,c],rad/6) for c in range(3)]);o=np.clip(o,0,None);o=np.clip(o/(1+.12*o),0,1)**(1/2.2)
    Image.fromarray((o*255).astype(np.uint8)).save(O+nme+'.webp',quality=80 if rad<10 else 93)
# --- profundidad: el local es una caja en perspectiva; disparidad por plano + mostradores
w,h=1800,1013;y,x=np.mgrid[0:h,0:w].astype(np.float32);vx,vy=1500.,490.
D=np.maximum.reduce([np.ones_like(x),(vx-x)/(vx-1005),(x-vx)/(1640-vx)*1.0,(y-vy)/(685-vy),(vy-y)/(vy-315)])
def box(poly,d):
    m=Image.new('L',(w,h));ImageDraw.Draw(m).polygon(poly,fill=255);g=np.asarray(m)>0;D[g]=np.maximum(D[g],0)*0+(d(x,y)[g] if callable(d) else d)
box([(1003,612),(1090,583),(1222,585),(1220,735),(1125,803),(1000,772)],1.6)
box([(236,782),(690,664),(897,690),(897,975),(860,1013),(236,1013)],lambda x,y:2.5+.5*np.clip((y-664)/349,0,1))
D=np.clip((D-1)/2.2,0,1);D=nd.maximum_filter(D,9);D=nd.gaussian_filter(D,7)
Image.fromarray((D*255).astype(np.uint8)).resize((640,360),Image.LANCZOS).save(O+'profundidad.webp',quality=90)
