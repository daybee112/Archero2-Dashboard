import json, numpy as np, cv2, pickle, collections
from PIL import Image, ImageDraw, ImageFont
exec(open('canon.py').read())
S_=pickle.load(open('/tmp/samples.pkl','rb'))
for s in S_:
    if s.get('grp')==22: s['name']='Meteor Split'
    if s.get('grp')==23: s['name']='Swordstrike Aerie'
    if s.get('grp')==24: s['name']="Sprite's Awe"   # the reader's references showed this one is Sprite's Awe, not Potion Spring
bd=json.load(open('/home/claude/archero2-dashboard/app/build-data.json'))
Q=['Rare','Epic','Epic+1','Epic+2','Legendary','Legendary+1','Legendary+2','Legendary+3','Mythic']
TYPES=['ability','enhancement','blessing','etched']
FAM=['Sprite','Sword Strike','Meteor','Plant','Circle','Main Weapon','Elemental',None]
def unlock(c):   # popup lock icon sits top-right: the tile is mirror-symmetric there, so copy the top-left corner over it
    c=c.copy(); c[0:62,150:]=c[0:62,:CW-150][:,::-1]; return c
YY,XX=np.mgrid[0:CH,0:CW]; RAD=np.hypot(XX-108,YY-101)
def galpha(c):   # the white symbol only: keep it inside the emblem so rim highlights and frame shine are left alone
    g=c.astype(float); mx=g.max(2); mn=g.min(2)
    al=np.clip((mx-185)/55,0,1)*np.clip((95-(mx-mn))/50,0,1)
    # whole symbol = the bright blobs that reach the emblem centre; rim shine is a separate blob and is left out
    m=(al>0.08).astype(np.uint8); m[RAD>66]=0
    n,lab=cv2.connectedComponents(cv2.dilate(m,np.ones((3,3),np.uint8)))
    keep=[k for k in np.unique(lab[RAD<36]) if k!=0]
    return al*np.isin(lab,keep)
def compose(frame, src):
    hole=(cv2.dilate((galpha(frame)>0.12).astype(np.uint8),np.ones((9,9),np.uint8))>0).astype(np.uint8)
    base=cv2.inpaint(frame,hole,7,cv2.INPAINT_TELEA).astype(float)
    a=galpha(src)[...,None]; glow=cv2.GaussianBlur(a,(0,0),4)[...,None]*0.5 if a.ndim==2 else cv2.GaussianBlur(a[...,0],(0,0),4)[...,None]*0.5
    out=base*(1-glow)+255*glow; out=out*(1-a)+255*a; return np.clip(out,0,255).astype(np.uint8)
def alpha_of(c, popup):
    bg=np.array([254,248,224] if popup else [33,40,74]); d=np.abs(c.astype(int)-bg).sum(2)
    m=(d>55).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(m); k=1+int(np.argmax(st[1:,4])); m=(lab==k).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    # fill holes: anything the outside background can't reach is part of the tile (white glyphs on popups matched the cream)
    n,lab=cv2.connectedComponents((1-m).astype(np.uint8))
    edge=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))
    m=(~np.isin(lab,[k for k in edge if k!=0] or [-1]) | (m>0)).astype(np.uint8)
    m=cv2.erode(m,np.ones((2,2),np.uint8))
    m[:3]=0   # rows above the tile's top edge belong to the tile above in the grid
    return cv2.GaussianBlur(m.astype(float),(3,3),0)
# frames: one per (type, level), from a tile with no lock (grid first)
FR={}
for s in sorted(S_, key=lambda s:(s['popup'], s['lock'])):
    k=(s['type'],s['q'])
    if k not in FR: FR[k]=(unlock(s['crop']) if s['lock'] else s['crop'], s['popup'])
# glyph source per rune: a sharp sample (popup without lock, then grid)
GS={}
for s in sorted(S_, key=lambda s:(not (s['popup'] and not s['lock']), s['popup'])):
    GS.setdefault((s['type'],s['name']), s)
REAL={}
for s in sorted(S_, key=lambda s:s['lock']):   # a locked popup still counts once its lock is painted out
    if s['lock']: s=dict(s, crop=unlock(s['crop']))
    REAL.setdefault((s['type'],s['name'],s['q']), s)
icons={}; kind={}
for t in TYPES:
    for x in bd['runes'][t]:
        n=x['name']
        for q in Q:
            if (t,n,q) in REAL:
                s=REAL[(t,n,q)]; c=s['crop']; icons[(t,n,q)]=(c, alpha_of(c,s['popup'])); kind[(t,n,q)]='real'
            elif (t,n) in GS and (t,q) in FR:
                f,fp=FR[(t,q)]; c=compose(f, GS[(t,n)]['crop']); icons[(t,n,q)]=(c, alpha_of(f,fp)); kind[(t,n,q)]='made'
pickle.dump((icons,kind),open('/tmp/icons.pkl','wb'))
if __name__=='__main__' and 'noprint' in globals(): pass
# contact sheet
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13); FB=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15)
CS=86; LW=230; rows=[]
for t in TYPES:
    rows.append(('head',t))
    L=sorted(bd['runes'][t], key=lambda x:(FAM.index(x.get('family')), x['name']))
    for x in L: rows.append(('rune',t,x['name'],x.get('family')))
H=sum(30 if r[0]=='head' else CS+10 for r in rows)+40; W=LW+CS*9+10
img=Image.new('RGB',(W,H),(246,246,246)); dr=ImageDraw.Draw(img)
for j,q in enumerate(['Rare','Epic','Epic+1','Epic+2','Leg','Leg+1','Leg+2','Leg+3','Mythic']): dr.text((LW+j*CS+8,12),q,fill=(0,0,0),font=F)
y=36; num=0; numbering={}
guess={(s['type'],s['name']) for s in S_ if s.get('guess')}
for r in rows:
    if r[0]=='head':
        dr.text((6,y+6),r[1].upper(),fill=(40,40,120),font=FB); dr.line((6,y+26,W-6,y+26),fill=(170,170,200)); y+=30; continue
    _,t,n,fam=r; num+=1; numbering[num]=(t,n)
    dr.text((6,y+12),f"{num}. {n}{' ?' if (t,n) in guess else ''}",fill=(0,0,0),font=F)
    dr.text((6,y+32),(fam or '')+('' if (t,n) in GS else '  · not seen yet'),fill=(120,120,120) if (t,n) in GS else (190,60,60),font=F)
    for j,q in enumerate(Q):
        k=(t,n,q)
        if k in icons:
            c,a=icons[k]; rgb=Image.fromarray(c); al=Image.fromarray((a*255).astype(np.uint8))
            th=rgb.resize((CS-6,int((CS-6)*CH/CW)),Image.LANCZOS); ta=al.resize(th.size,Image.LANCZOS)
            img.paste(th,(LW+j*CS,y),ta)
            if kind[k]=='made': dr.text((LW+j*CS+CS-16,y+2),'*',fill=(200,0,0),font=FB)
    y+=CS+10
dr.text((6,H-24),"* = made from another rune's frame (not a real screenshot of this one)",fill=(200,0,0),font=F)
img.save('rune-names-check.png'); json.dump({k:list(v) for k,v in numbering.items()},open('numbering.json','w'))
print(img.size, sum(1 for v in kind.values() if v=='real'), sum(1 for v in kind.values() if v=='made'))
