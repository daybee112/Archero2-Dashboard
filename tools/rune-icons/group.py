import json, numpy as np, cv2, collections
from PIL import Image, ImageDraw, ImageFont
exec(open('extract.py').read().split("def tiles")[0])
R=json.load(open('tiles.json')); SH={}
def body(r):
    if r['f'] not in SH: SH[r['f']]=np.asarray(Image.open(SRC+r['f']+'.png').convert('RGB'))
    a=SH[r['f']]; x,y,w,h=r['x'],r['y'],r['w'],r['h']; bx=x+(w-196)//2
    return a[y:y+196,bx:bx+196]
def gvec(t):
    g=t[35:160,40:156].astype(float); mx=g.max(2); mn=g.min(2); m=((mx>210)&(mx-mn<70)).astype(np.uint8)*255
    m=cv2.GaussianBlur(m,(5,5),0)
    v=cv2.resize(m,(40,43),interpolation=cv2.INTER_AREA).astype(float).ravel(); v-=v.mean(); return v/np.linalg.norm(v)
for r in R: r['_v']=gvec(body(r))
groups=[]
for ty in ['enhancement','blessing','etched','ability']:
    T=[r for r in R if r['type']==ty]
    G=[]
    for r in T:
        best=None
        for g in G:
            s=float(np.mean([r['_v']@o['_v'] for o in g]))
            if s>0.84 and (best is None or s>best[0]): best=(s,g)
        if best: best[1].append(r)
        else: G.append([r])
    for g in G:
        votes=collections.Counter(r['name'] for r in g)
        groups.append((ty,votes.most_common(1)[0][0],votes,g))
# contact sheet: per group: label + one tile per quality
Q=['Rare','Epic','Epic+1','Epic+2','Legendary','Legendary+1','Legendary+2','Legendary+3']
S=64; W=260+S*len(Q); H=(len(groups)+1)*(S+6)
img=Image.new('RGB',(W,H),(245,245,245)); dr=ImageDraw.Draw(img)
try: F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
except: F=None
LBL=['Rare','Epic','Epic+1','Epic+2','Leg','Leg+1','Leg+2','Leg+3']
for j,q in enumerate(LBL): dr.text((260+j*S+6,20),q,fill=(0,0,0),font=F)
out=[]
for i,(ty,name,votes,g) in enumerate(groups):
    y=(i+1)*(S+6)
    dr.text((6,y+8),f"{i+1}. {name}{'' if len(votes)==1 and ty!='etched' else ' ?'}",fill=(0,0,0),font=F); dr.text((6,y+28),f"{ty} · {len(g)} tiles",fill=(90,90,90),font=F)
    if len(votes)>1: dr.text((6,y+44),"or: "+", ".join(f"{n}" for n,_ in votes.most_common()[1:3]),fill=(160,60,60),font=F)
    for j,q in enumerate(Q):
        rs=[r for r in g if r['q']==q]
        if rs: img.paste(Image.fromarray(body(rs[0])).resize((S-4,S-4)),(260+j*S,y))
    out.append(dict(n=i+1,type=ty,name=name,tiles=[[r['f'],r['x'],r['y'],r['q']] for r in g]))
img.save('/home/claude/runeicons/rune-names-check.png'); json.dump(out,open('groups.json','w'))
print(len(groups)); print([(o['n'],o['type'],o['name'],len(o['tiles'])) for o in out])
