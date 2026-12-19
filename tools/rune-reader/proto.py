import json, numpy as np, cv2
from PIL import Image
APP='/home/claude/archero2-dashboard/app/'
N=40; GL=0.36; PAD={'profile':0.08,'preset':0}
def wmap(a):   # per-pixel whiteness the reader uses
    mn=a.min(2).astype(float); return np.clip((mn-120)/120,0,1)
def desc_w(W, box):
    x0b,y0b,x1b,y1b=box; cx=(x0b+x1b)/2; cy=(y0b+y1b)/2; r=GL*min(x1b-x0b,y1b-y0b)
    x0=int(round(cx-r)); y0=int(round(cy-r)); side=max(2,int(round(2*r)))
    out=np.zeros(N*N); cnt=np.zeros(N*N); H,Wd=W.shape
    ys,xs=np.mgrid[0:side,0:side]; sx=x0+xs; sy=y0+ys; ok=(sx>=0)&(sy>=0)&(sx<Wd)&(sy<H)
    k=(np.minimum(N-1,(ys*N//side))*N+np.minimum(N-1,(xs*N//side)))[ok]
    np.add.at(out,k,W[sy[ok],sx[ok]]); np.add.at(cnt,k,1)
    return np.where(cnt>0,out/np.maximum(cnt,1),0).reshape(N,N)
def ncc(p,q,dx=0,dy=0):
    # q shifted relative to p like the JS: compare p[y-dy,x-dx] with q[y,x]
    H=N; ys=slice(max(0,dy),min(N,N+dy)); xs=slice(max(0,dx),min(N,N+dx))
    ps=slice(max(0,-dy),min(N,N-dy)); px=slice(max(0,-dx),min(N,N-dx))
    a=p[ps,px].ravel(); b=q[ys,xs].ravel(); a=a-a.mean(); b=b-b.mean(); d=np.sqrt((a*a).sum()*(b*b).sum()); return float((a*b).sum()/d) if d else 0
def best(p,q,R=2):
    return max((ncc(p,q,dx,dy),dx,dy) for dy in range(-R,R+1) for dx in range(-R,R+1))
meta=json.load(open(APP+'rune-refs.json')); sp=np.asarray(Image.open(APP+'rune-refs.jpg').convert('RGB')); C=meta['cell']; Wsp=wmap(sp)
REFS=[]
for k,r in enumerate(meta['refs']):
    bx=(k%meta['cols'])*C; by=(k//meta['cols'])*C
    REFS.append(dict(r, d=desc_w(Wsp,[bx,by,bx+C,by+C]), src='ref'))
