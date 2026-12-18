import json, numpy as np, cv2
from PIL import Image
SRC='/home/claude/vids/runeshots/'
R=json.load(open('tiles.json')); SH={}
def digmask(a):
    a=a.astype(int); return ((a[...,0]>200)&(a[...,1]>165)).astype(np.uint8)
V=[];idx=[];crops=[]
for i,r in enumerate(R):
    if r['h']<214: continue
    if r['f'] not in SH: SH[r['f']]=np.asarray(Image.open(SRC+r['f']+'.png').convert('RGB'))
    a=SH[r['f']]; x,y,w,h=r['x'],r['y'],r['w'],r['h']; cx=x+w//2
    m=digmask(a[y+h-45:y+h-16, cx-11:cx+12])
    # keep the biggest blob (the digit)
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    if n<2: continue
    k=1+int(np.argmax(st[1:,4])); m=(lab==k).astype(np.uint8)
    ys,xs=np.nonzero(m); m=m[ys.min():ys.max()+1, xs.min():xs.max()+1]*255
    v=cv2.resize(m,(10,14),interpolation=cv2.INTER_AREA).astype(np.float32).ravel()/255
    V.append(np.r_[v, m.shape[1]/m.shape[0]*2]); idx.append(i); crops.append(cv2.resize(m,(30,42),interpolation=cv2.INTER_NEAREST))
V=np.array(V,np.float32)
_,lab,cent=cv2.kmeans(V,3,None,(cv2.TERM_CRITERIA_EPS+cv2.TERM_CRITERIA_MAX_ITER,100,1e-3),10,cv2.KMEANS_PP_CENTERS)
lab=lab.ravel()
sheet=np.zeros((3*46,30*34),np.uint8)
for c in range(3):
    ks=[j for j in range(len(idx)) if lab[j]==c][:30]
    for t,j in enumerate(ks): sheet[c*46:c*46+42, t*34:t*34+30]=crops[j]
Image.fromarray(sheet).save('/tmp/digits.png')
json.dump({str(idx[j]):int(lab[j]) for j in range(len(idx))},open('dclusters.json','w'))
print([int((lab==c).sum()) for c in range(3)])
