# Cut rune tiles out of the inventory grid screenshots, label type / tier / +N / name.
import json, sys, numpy as np, cv2
from PIL import Image
SRC='/home/claude/vids/runeshots/'
R='/home/claude/archero2-dashboard/app/'
FTYPE={'s01':'enhancement','s02':'enhancement','s03':'enhancement','s04':'enhancement','s05':'ability','s06':'ability','s07':'ability','s08':'ability',
       's09':'blessing','s10':'blessing','s11':'blessing','s12':'etched','s13':'etched','s14':'etched'}
bd=json.load(open(R+'build-data.json'))
d=json.load(open(R+'rune-refs.json')); sp=np.asarray(Image.open(R+'rune-refs.jpg').convert('RGB')).astype(float); C=d['cell']; cols=d['cols']
def gmask(a):
    mx=a.max(2); mn=a.min(2); return ((mx>215)&(mx-mn<60)).astype(float)
def norm(m):
    ys,xs=np.nonzero(m>0)
    if len(xs)<20: return None
    m=m[ys.min():ys.max()+1, xs.min():xs.max()+1]
    v=np.asarray(Image.fromarray((m*255).astype(np.uint8)).resize((32,32),Image.BILINEAR)).astype(float).ravel()
    v-=v.mean(); n=np.linalg.norm(v); return v/n if n else None
refs=[]
for i,r in enumerate(d['refs']):
    c=sp[(i//cols)*C:(i//cols)*C+C,(i%cols)*C:(i%cols)*C+C][int(C*.25):int(C*.75),int(C*.25):int(C*.75)]
    v=norm(gmask(c))
    if v is not None: refs.append((r['name'],r['type'],v))
def tiles(a):
    # non-navy pixels in the grid area -> components
    Y0,Y1=1262,2228
    reg=a[Y0:Y1].astype(int); bg=np.array([33,40,74])
    m=(np.abs(reg-bg).sum(2)>60).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    out=[]
    for k in range(1,n):
        x,y,w,h,ar=st[k]
        if w<150 or h<150: continue
        if y<=2 or y+h>=Y1-Y0-2: continue
        out.append((x,y+Y0,w,h,(lab[y:y+h,x:x+w]==k)))
    return out
def tier(t):
    r,g,b=t[150:175,25:45].reshape(-1,3).mean(0)
    return 'Rare' if b>r+80 else 'Epic' if b>g+80 else 'Legendary'
recs=[]
for f in sorted(FTYPE):
    a=np.asarray(Image.open(SRC+f+'.png').convert('RGB'))
    for (x,y,w,h,mk) in tiles(a):
        crop=a[y:y+h,x:x+w]
        # tile body: the 196-ish square; find its top-left via the mask's bbox
        recs.append(dict(f=f,x=int(x),y=int(y),w=int(w),h=int(h),type=FTYPE[f]))
json.dump(recs,open('tiles.json','w'))
import collections
print(len(recs), collections.Counter((r['w']//10*10,r['h']//10*10) for r in recs).most_common(8))
