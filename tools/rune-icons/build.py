import json, numpy as np, cv2, collections
from PIL import Image
exec(open('canon.py').read())
R=json.load(open('tiles.json')); G=json.load(open('groups.json'))
SH={}
def img(f):
    if f not in SH: SH[f]=np.asarray(Image.open(SRC+f+'.png').convert('RGB'))
    return SH[f]
gname={}
for g in G:
    for f,x,y,q in g['tiles']: gname[(f,x,y)]=g['n']
S_=[]  # samples: dict(src, type, q, name, crop, lock)
for r in R:
    S_.append(dict(src=r['f'],x=r['x'],y=r['y'],type=r['type'],q=r['q'],grp=gname[(r['f'],r['x'],r['y'])],crop=grid_canon(img(r['f']),r),lock=False,popup=False))
POP=[('p1','enhancement','Epic','Vine Bind',1),('p2','enhancement','Epic+1','Vine Bind',1),('p3','enhancement','Epic+2','Vine Bind',1),('p4','enhancement','Legendary','Vine Bind',1),
     ('p5','enhancement','Legendary+1','Vine Bind',1),('p6','enhancement','Legendary+2','Vine Bind',1),('p7','enhancement','Legendary+3','Rootguard',1),
     ('q1','etched','Legendary+1','Elemental Crit',1),('q2','etched','Legendary+2','Sprite Assist',1),('q3','etched','Legendary+3','Arrow of Echoes',0),
     ('q4','ability','Rare','Healing Sprite',1),('q5','ability','Rare','Melee Sprite',1),('q6','blessing','Legendary+3','Guardian',0),
     ('q7','etched','Legendary+1','Echo Scythe',0),('q8','etched','Epic','Echo Scythe',0),('q9','etched','Epic+2','Orbital Orb',0),
     ('q10','ability','Legendary+1','Sword of Time',1),('q11','ability','Legendary+1','Strike Potion',1),
     ('q12','enhancement','Legendary+2','Sprite Link',1),('q13','enhancement','Legendary+3','Sprite Multishot',1),('q14','etched','Epic',"Sprite's Awe",1),('q15','etched','Legendary+1',"Sprite's Awe",1),
     ('q16','enhancement','Mythic',"Sharp Arrow",0),
     ('q17','ability','Mythic',"Arrow Rain",0),
     ('q18','enhancement','Mythic',"Flamenox Seal",0),
     ('q19','ability','Mythic',"Arrow Rain",0),
     ('q20','enhancement','Mythic',"Frostshock Seal",0),
     ('q21','ability','Mythic',"Flamenox Touch",0),
     ('q22','ability','Mythic',"Frostshock Touch",0),
     ('q23','enhancement','Mythic',"Dragonflight Sword",0),
     ('q24','enhancement','Mythic',"Ricochet Strike",0),
     ('q25','ability','Mythic',"Sword of Time",0),
     ('q26','enhancement','Mythic',"Sprite Multishot",0),
     ('q27','enhancement','Mythic',"Sprite Link",0),
     ('q28','enhancement','Mythic',"Spin SPD Up",0),
     ('q29','enhancement','Mythic',"Sawblade Circle",0),
     ('q30','ability','Mythic',"Ring of Agony",0),
     ('q31','ability','Mythic',"Circle",0),
     ('q32','ability','Mythic',"Healing Sprite",0),
     ('q33','ability','Mythic',"Melee Sprite",0),
     ('q34','ability','Mythic',"Star of Time",0),
     ('q35','ability','Mythic',"Star of Fury",0),
     ('q36','enhancement','Mythic',"Potion Magnet",0),
     ('q37','enhancement','Mythic',"Giant Meteor",0),
     ('q38','etched','Legendary+1','Echo Scythe',0),('q39','etched','Legendary','Potion Spring',0),('q40','etched','Legendary','Potion Spring',0)]
for f,t,q,n,lk in POP: S_.append(dict(src=f,type=t,q=q,name=n,crop=popup_canon(img(f)),lock=bool(lk),popup=True))
def gvec(c):
    g=c[42:168,52:170].astype(float); mx=g.max(2); mn=g.min(2)
    al=np.clip((mx-185)/55,0,1)*np.clip((95-(mx-mn))/50,0,1)
    v=cv2.resize(cv2.GaussianBlur(al,(3,3),0),(48,52),interpolation=cv2.INTER_AREA).ravel(); v=v-v.mean(); return v/np.linalg.norm(v)
for s in S_: s['v']=gvec(s['crop'])
# group -> name, with Daby's corrections (Dec 18)
GN={g['n']:g['name'] for g in G}
GN.update({3:'Sprite Multishot',18:'Sword Strike Split',19:'Pulsing Orb',21:'Arrow of Echoes',28:'Sword of Time',38:'Strike Potion',13:"Rabbit's Foot"})
for s in S_:
    if not s['popup']: s['name']=GN[s['grp']]
def nearest(s, cands):   # mean similarity to labelled samples of each candidate name
    sc={}
    for n in cands:
        L=[o['v'] for o in S_ if o.get('anchor') and o['name']==n and o['type']==s['type']]
        if L: sc[n]=float(np.mean([s['v']@v for v in L]))
    return max(sc,key=sc.get), sc
for s in S_:
    if s['popup']: s['anchor']=True
# group 7: Sawblade at Epic+1/Epic+2/Leg+1, Spin SPD Up at Epic/Leg; group 13: Lucky Shadow at Epic+2
for s in S_:
    if s.get('grp')==7 and s['q'] in ('Epic+1','Epic+2','Legendary+1'): s['name']='Sawblade Circle'; s['anchor']=True
    if s.get('grp')==7 and s['q'] in ('Epic','Legendary'): s['name']='Spin SPD Up'; s['anchor']=True
    if s.get('grp')==13 and s['q']=='Epic+2': s['name']='Lucky Shadow'; s['anchor']=True
    if s.get('grp')==13 and s['q']!='Epic+2': s['anchor']=True
log=[]
for s in S_:
    if s['popup'] or s.get('anchor'): continue
    g=s.get('grp')
    cands={7:['Sawblade Circle','Spin SPD Up'],29:['Melee Sprite','Healing Sprite'],28:['Sword of Time','Strike Potion'],38:['Sword of Time','Strike Potion'],
           22:['Echo Scythe','Orbital Orb','Pulsing Orb','Arrow of Echoes'],23:['Echo Scythe','Orbital Orb','Pulsing Orb','Arrow of Echoes']}.get(g)
    if cands:
        n,sc=nearest(s,cands); log.append((g,s['q'],s['name'],'->',n,{k:round(v,2) for k,v in sc.items()})); s['name']=n
for l in log: print(*l)
json.dump([{k:v for k,v in s.items() if k not in ('crop','v')} for s in S_],open('samples.json','w'))
import pickle; pickle.dump(S_,open('/tmp/samples.pkl','wb'))
