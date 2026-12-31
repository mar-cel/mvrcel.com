"""Renders the placeholder hero loop. Delete once the real video is in."""
import numpy as np, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter
W,H,FPS,T=1920,1080,24,12
N=FPS*T; F=900; CX,HY=W/2,770; CAM=5; TZ=200
out=sys.argv[1]
rng=np.random.default_rng(7)

def noise(w,h,p,sx=1):  # periodic, so scrolling it loops
    fx=np.fft.fftfreq(w)*w*sx; fy=np.fft.fftfreq(h)*h
    r=np.hypot(fx[None],fy[:,None]); r[0,0]=1
    a=np.fft.ifft2(np.fft.fft2(rng.normal(size=(h,w)))*r**-p).real
    a=(a-a.mean())/a.std(); return np.clip(a*.22+.5,0,1).astype('f4')
fogA,fogB=noise(W,H,1.9,.45),noise(W,H,1.7,.6)

def P(X,h,z): return (CX+X*F/z, HY-(h-CAM)*F/z)
S=2
def layer(fn):
    im=Image.new('L',(W*S,H*S)); d=ImageDraw.Draw(im); fn(d)
    return np.asarray(im.resize((W,H),Image.LANCZOS),'f4')/255
def poly(d,pts,v=255): d.polygon([(x*S,y*S) for x,y in pts],fill=v)
def line(d,a,b,w): d.line([a[0]*S,a[1]*S,b[0]*S,b[1]*S],fill=255,width=max(1,round(w*S)))
def cable(z): return 3+149*((z+380)/(TZ+380))**2 if z<=TZ else 3+149*((TZ+640-z)/640)**2

def tower(d):
    for s in(-1,1):
        for lo,hi,w in((-10,50,9),(50,84,8),(84,118,7),(118,152,6)):
            c=s*13.5; poly(d,[P(c-w/2,lo,TZ),P(c+w/2,lo,TZ),P(c+w/2,hi,TZ),P(c-w/2,hi,TZ)])
    for h,t in((149,9),(118,8),(84,8),(50,8)):
        poly(d,[P(-13.5,h-t/2,TZ),P(13.5,h-t/2,TZ),P(13.5,h+t/2,TZ),P(-13.5,h+t/2,TZ)])
def wires(d):
    for s in(-1,1):
        zs=np.concatenate([np.linspace(9,60,60),np.linspace(60,TZ,40)])
        for a,b in zip(zs,zs[1:]):
            line(d,P(s*13.5,cable(a),a),P(s*13.5,cable(b),b),max(1.6,1.1*F/a))
        for z in range(20,TZ,12): line(d,P(s*13.5,0,z),P(s*13.5,cable(z),z),max(.7,.14*F/z))
def deck(d):
    poly(d,[P(-15,0,4),P(15,0,4),P(15,0,900),P(-15,0,900)])
    for s in(-1,1):
        poly(d,[P(s*13.5,1.5,4),P(s*13.5,1.5,900),P(s*13.5,-3,900),P(s*13.5,-3,4)])
        for z in range(24,TZ,24):
            line(d,P(s*12.6,0,z),P(s*12.6,9,z),max(.8,.25*F/z)); line(d,P(s*12.6,9,z),P(s*10.8,9.4,z),max(.8,.2*F/z))
tw,wr,dk=layer(tower),layer(wires),layer(deck)
def marks(d):
    for X in(-7,-3.5,3.5,7):
        for z in range(8,260,8): poly(d,[P(X-.1,0,z),P(X+.1,0,z),P(X+.1,0,z+3),P(X-.1,0,z+3)])
mk=layer(marks)
yy,xx=np.mgrid[0:H,0:W].astype('f4')
def mix(a,b,m): return a+(b-a)*m[...,None]
c=lambda h:np.array([int(h[i:i+2],16) for i in(0,2,4)],'f4')/255
stops=[(0,'240806'),(.3,'6d1508'),(.55,'cf3a12'),(.71,'ff8a4a'),(1,'5a1208')]
v=yy[:,0]/H
sky=np.stack([np.interp(v,[s[0] for s in stops],[c(s[1])[i] for s in stops]) for i in range(3)],-1)[:,None].repeat(W,1).astype('f4')
bx,by=CX,HY-40
dx,dy=xx-bx,yy-by; R=np.hypot(dx,dy); A=np.arctan2(dx,-dy)
glow=np.exp(-(R/420)**2)+.45*np.exp(-(R/900)**2)
low=np.exp(-((yy-HY)/150)**2); vig=1-.5*np.clip(((xx-CX)/W*1.7)**2+((yy-H*.45)/H*1.1)**2,0,1)
dark=c('140504')
cars=[(X,o) for X,o in zip(np.tile([-8.8,-5.2,5.2,8.8],4),np.linspace(0,1,16,endpoint=False)*7%1)]
def spot(img,x,y,r,col,k):
    m=int(r*4)+2; x0,x1,y0,y1=max(0,int(x)-m),min(W,int(x)+m),max(0,int(y)-m),min(H,int(y)+m)
    if x0>=x1 or y0>=y1:return
    g=np.exp(-((xx[y0:y1,x0:x1]-x)**2+(yy[y0:y1,x0:x1]-y)**2)/(r*r))
    img[y0:y1,x0:x1]+=g[...,None]*col*k
def frame(i):
    t=i/N; tau=2*np.pi*t
    fa=np.roll(fogA,int(W*t),1); fb=np.roll(np.roll(fogB,-int(W*t),1),int(120*np.sin(tau)),0)
    fog=np.clip((fa+fb)-.55,0,1)
    pulse=.78+.22*np.cos(tau*14)          # 70 bpm, 14 beats a loop
    img=sky*(.72+.5*fog[...,None])+glow[...,None]*c('ff9a5a')*.55*(.85+.15*pulse)
    b=0
    for k,(a0,sw,ph) in enumerate([(-1.05,.16,0),(-.68,.2,1.6),(-.3,.14,3.1),(.3,.14,.6),(.68,.2,4.1),(1.05,.16,2.4)]):
        a=a0+sw*np.sin(tau*2+ph)
        b=b+np.exp(-((A-a)/.034)**2)*(.65+.35*np.sin(tau*3+ph))
    img=img+(b*np.exp(-R/900)*(.35+.9*fog)*pulse*.62)[...,None]*c('ffc49a')
    img=mix(img,dark*1.6,tw*(1-.62*low*(.5+fog)).clip(0,1)*.95)
    img=mix(img,c('ffa468'),np.clip(low*(fog-.12)*1.25,0,.85))
    img=mix(img,dark,wr*.95)
    img=mix(img,dark*.9+glow[...,None]*c('ff6a2a')*.22,dk)
    img=img+(mk*.16)[...,None]*c('ffc49a')
    for z in range(24,TZ,24):
        for s in(-1,1):
            x,y=P(s*10.8,9.2,z); spot(img,x,y,max(2,34*8/z),c('ffd9a8'),.9); spot(img,x,y,max(8,34*30/z),c('ff8a3c'),.25)
    for X,o in cars:
        away=X>0; u=(o+(t if away else -t)*3)%1; z=9+(230*u)
        fade=np.clip(min(u,1-u)*10,0,1)
        for q in(-.8,.8):
            x,y=P(X+q,.9,z); col=c('ff2a12') if away else c('fff0d8')
            spot(img,x,y,max(1.5,F*.2/z),col,1.2*fade); spot(img,x,y,F*.8/z+2,col,.28*fade)
    img*=vig[...,None]
    img+=np.random.default_rng(i).normal(0,.012,(H,W,1))
    return (np.clip(img,0,1)*255).astype('u1')
if len(sys.argv)>2: Image.fromarray(frame(int(sys.argv[2]))).save(out); sys.exit()
from multiprocessing import Pool
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
with Pool(4) as pool:
    for f in pool.imap(frame,range(N)): p.stdin.write(f.tobytes())
p.stdin.close(); sys.exit(p.wait())
