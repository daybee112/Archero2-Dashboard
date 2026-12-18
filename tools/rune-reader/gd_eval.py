exec(open('gd.py').read())
S_=pickle.load(open('/tmp/samples.pkl','rb'))
for s in S_:
    if s.get('grp')==22: s['name']='Meteor Split'
    if s.get('grp')==23: s['name']='Swordstrike Aerie'
    if s.get('grp')==24: s['name']="Sprite's Awe"
TPL=[]
for k,r in enumerate(meta['refs']):
    bx=(k%meta['cols'])*C; by=(k//meta['cols'])*C; d=gdesc(Wsp,[bx,by,bx+C,by+C])
    if d is not None: TPL.append(dict(type=r['type'],name=r['name'],d=d,src='ref'))
tmpl_geo={(o['type'],o['name'],o['src']):o['geo'] for o in pickle.load(open('/tmp/tmpl.pkl','rb'))}
for s in S_:
    W=wmap(s['crop']); L=140
    d=gdesc(W,[108-L/2,101-L/2,108+L/2,101+L/2])
    if d is not None: TPL.append(dict(type=s['type'],name=s['name'],d=d,src=s['src']))
pickle.dump(TPL,open('/tmp/gtpl.pkl','wb'))
R=json.load(open('base.json')); rows=pickle.load(open('/tmp/rows.pkl','rb')); FIX='/home/claude/archero2-dashboard/tests/fixtures/runes/'
cache={}; res=[]
for r in rows:
    f=r['f']
    if f not in cache:
        p=FIX+f if os.path.exists(FIX+f) else '/home/claude/pv/frames/'+f; cache={f:wmap(np.asarray(Image.open(p).convert('RGB')))}
    W=cache[f]; s=R[f]['slots'][r['i']]; b=s['box']; pd=PAD[r['lay']]*(b[2]-b[0])
    d=gdesc(W,[b[0]-pd,b[1]-pd,b[2]+pd,b[3]+pd])
    sc={}
    if d is not None:
        for t in TPL:
            if t['type']==r['type']: sc[t['name']]=max(sc.get(t['name'],-1),nccs(d,t['d']))
    r['g']=sc; r['gd']=d
pickle.dump(rows,open('/tmp/rows2.pkl','wb'))
def good(r,n): return (n==r['truth']) if r['kind']=='order' else (n in r['truth'])
ok=0; errs=collections.Counter(); none=0
for r in rows:
    if not r['g']: none+=1; continue
    top=max(r['g'],key=r['g'].get); ok+=good(r,top)
    if not good(r,top): errs[('/'.join(r['truth']) if r['kind']=='sets' else r['truth'])[:45],top]+=1
print('glyph desc top1', ok, len(rows), 'none', none); print(errs.most_common(15))
