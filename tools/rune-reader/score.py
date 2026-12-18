import json, sys, collections, re
R=json.load(open(sys.argv[1]))
src=open('/home/claude/archero2-dashboard/tests/runes.py').read()
exec(src[src.index('EXPECT = {'):src.index('async def main')])
G=json.load(open('/home/claude/pv/groups.json')); RO=json.load(open('/home/claude/pv/roster_now.json'))
truth={}
for f,(lay,names) in EXPECT.items(): truth[f]=('order',names)
for g in G:
    mid=g['best'][1]; m=RO.get(mid) or {}
    if mid in ('m-prodegie',): continue
    ru=json.loads(json.dumps((m.get('preset') or {}).get('runes') or {}))
    if mid=='m-muffinknight': ru['blessing']=[x if x['name']!='Revive' else {'name':'Guardian','q':x.get('q')} for x in ru.get('blessing',[])]
    for f in g['frames']: truth[f]=('sets',{t:sorted(x['name'] for x in ru.get(t,[]) if x and x.get('name')) for t in ru})
ok=bad=unsure=0; errs=collections.Counter(); per=collections.Counter()
for f,(kind,T) in truth.items():
    r=R.get(f)
    if not r or not r.get('slots'): per['no read']+=1; continue
    S=r['slots']
    if kind=='order':
        for s,n in zip(S,T):
            if s['name']==n: ok+=1
            elif s['name'] is None: unsure+=1; errs[('unsure',n,s.get('guess'))]+=1
            else: bad+=1; errs[(n,s['name'])]+=1
    else:
        for t,names in T.items():
            got=sorted(s['name'] for s in S if s['type']==t and s['name'])
            nun=sum(1 for s in S if s['type']==t and not s['name'] and not s['empty'])
            c1=collections.Counter(names); c2=collections.Counter(got)
            hit=sum((c1&c2).values()); ok+=hit; miss=c1-c2; extra=c2-c1
            unsure+=min(nun,sum(miss.values()))
            wrong=sum(extra.values()); bad+=wrong
            for (a,b) in zip(sorted(miss.elements()),sorted(extra.elements())): errs[(a,b)]+=1
print(f"correct {ok}  wrong {bad}  unsure {unsure}  frames {len(truth)}  {dict(per)}")
for k,v in errs.most_common(25): print(v,k)
