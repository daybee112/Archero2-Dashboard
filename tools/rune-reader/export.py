import pickle, json, numpy as np, collections
from PIL import Image
TPL=pickle.load(open('/tmp/gtpl.pkl','rb'))
seen=collections.Counter(); keep=[]
for t in TPL:
    k=(t['type'],t['name'])
    if t['src']=='ref' or seen[k]<6: keep.append(t); seen[k]+= t['src']!='ref'
C=32; cols=16; rows=(len(keep)+cols-1)//cols
sp=np.zeros((rows*C,cols*C),np.uint8)
for i,t in enumerate(keep): sp[(i//cols)*C:(i//cols+1)*C,(i%cols)*C:(i%cols+1)*C]=np.round(np.clip(t['d'],0,1)*255)
Image.fromarray(sp).save('/home/claude/archero2-dashboard/app/rune-glyphs.png')
json.dump({"cell":C,"cols":cols,"note":"Dec 18: rune symbols cut to their own outline and scaled to 32x32 (whiteness), from the old popup references and Daby's inventory and popup screenshots. The reader compares a screen's rune the same way. Built by tools/rune-reader.","refs":[{"name":t['name'],"type":t['type'],"src":t['src']} for t in keep]},open('/home/claude/archero2-dashboard/app/rune-glyphs.json','w'),separators=(',',':'))
print(len(keep))
