# Pack every rune icon (type, name, level) into one sprite for the app.
import pickle, json, numpy as np
from PIL import Image
icons,kind=pickle.load(open('/tmp/icons.pkl','rb'))
W,H=64,67; COLS=16
keys=sorted(icons, key=lambda k:(k[0],k[1],k[2]))
rows=(len(keys)+COLS-1)//COLS
sp=Image.new('RGBA',(COLS*W,rows*H),(0,0,0,0)); idx={}
for i,k in enumerate(keys):
    c,a=icons[k]; im=Image.fromarray(np.dstack([c,(a*255).astype(np.uint8)])).resize((W,H),Image.LANCZOS)
    sp.paste(im,((i%COLS)*W,(i//COLS)*H)); idx[f"{k[1]}|{k[2]}"]=i
out='/home/claude/archero2-dashboard/app/'
sp.save(out+'rune-icons.webp','WEBP',quality=70,method=6)
json.dump({"cols":COLS,"w":W,"h":H,"rows":rows,"icons":idx,"note":"Dec 18: one icon per rune per level (Rare..Legendary+3), cut from Daby's inventory and popup screenshots; levels missing for a rune use its symbol on another rune's frame at that level. No Mythic/Twinborn yet."},open(out+'rune-icons.json','w'),separators=(',',':'))
import os; print(len(keys), os.path.getsize(out+'rune-icons.webp'), sp.size)
