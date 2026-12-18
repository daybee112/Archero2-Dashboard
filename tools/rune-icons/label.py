import json, numpy as np, cv2, collections
from PIL import Image
exec(open('extract.py').read().split("recs=[]")[0])
recs=json.load(open('tiles.json'))
def digmask(a):
    a=a.astype(int); return ((a[...,0]>200)&(a[...,1]>165)).astype(np.uint8)
def dnorm(m):
    ys,xs=np.nonzero(m)
    if len(xs)<8: return None
    m=m[ys.min():ys.max()+1, xs.min():xs.max()+1].astype(np.uint8)*255
    v=cv2.resize(m,(12,16),interpolation=cv2.INTER_AREA).astype(float).ravel(); v-=v.mean(); n=np.linalg.norm(v); return v/n if n else None
# templates from popups: (file, digit); badge centre ~ (588,1142), digit box +-22
T={}
for f,dg in [('p2',1),('p3',2),('p5',1),('p6',2),('p7',3)]:
    a=np.asarray(Image.open(SRC+f+'.png').convert('RGB'))
    v=dnorm(digmask(a[1120:1164,572:605])); T.setdefault(dg,[]).append(v)
SH={}
for r in recs:
    if r['f'] not in SH: SH[r['f']]=np.asarray(Image.open(SRC+r['f']+'.png').convert('RGB'))
    a=SH[r['f']]; x,y,w,h=r['x'],r['y'],r['w'],r['h']; cx=x+w//2
    t=a[y:y+h, x+(w-196)//2: x+(w-196)//2+196]
    r['tier']=tier(t); plus=0
    if h>=214:
        v=dnorm(digmask(a[y+h-45:y+h-16, cx-11:cx+12]))
        if v is not None:
            sc={dg:max(float(v@tv) for tv in L) for dg,L in T.items()}; plus=max(sc,key=sc.get); r['dsc']=round(sc[plus],2)
        else: plus=-1
    r['plus']=plus
    g=t[40:150,45:150].astype(float); v=norm(gmask(g))
    sc=sorted(((float(v@rv),n) for n,ty,rv in refs if ty==r['type']), reverse=True) if v is not None else []
    best=[];
    for s,n in sc:
        if n not in [b[1] for b in best]: best.append((s,n))
    r['name']=best[0][1] if best else '?'; r['nsc']=round(best[0][0],2) if best else 0; r['alt']=best[1][1] if len(best)>1 else ''; r['asc']=round(best[1][0],2) if len(best)>1 else 0
    r['q']=r['tier']+(f"+{plus}" if plus>0 else '')
json.dump(recs,open('tiles.json','w'))
print(collections.Counter(r['q'] for r in recs))
print('bad plus', [ (r['f'],r['x'],r['y']) for r in recs if r['plus']==-1 or (r['plus']>0 and r.get('dsc',1)<0.6)])
print('weak names', [(r['f'],r['type'],r['name'],r['nsc'],r['alt'],r['asc']) for r in recs if r['nsc']<0.7 or r['nsc']-r['asc']<0.08])
