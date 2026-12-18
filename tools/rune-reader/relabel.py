# After build.py: fix sample names that the reference symbols clearly contradict (Dec 18). A sample is renamed only
# when the references match another rune at >= 0.9 and beat its own label by >= 0.1.
exec(open('/home/claude/reader/gd.py').read())
S_=pickle.load(open('/tmp/samples.pkl','rb'))
for s in S_:
    if s.get('grp') in (22,23,24): s['name']={22:'Meteor Split',23:'Swordstrike Aerie',24:"Sprite's Awe"}[s['grp']]
refs=[]
for k,r in enumerate(meta['refs']):
    bx=(k%meta['cols'])*C; by=(k//meta['cols'])*C; d=gdesc(Wsp,[bx,by,bx+C,by+C])
    if d is not None: refs.append((r['type'],r['name'],d))
log=[]
for s in S_:
    d=gdesc(wmap(s['crop']),[38,31,178,171])
    if d is None: continue
    sc={}
    for t,n,rd in refs:
        if t==s['type']: sc[n]=max(sc.get(n,-1),nccs(d,rd))
    top=max(sc,key=sc.get)
    if top!=s['name'] and sc[top]>=0.9 and sc[top]-sc.get(s['name'],-1)>=0.1:
        log.append((s['src'],s.get('x'),s.get('y'),s['q'],s['name'],'->',top)); s['name']=top
pickle.dump(S_,open('/tmp/samples.pkl','wb'))
for l in log: print(*l)
