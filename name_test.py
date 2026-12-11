"""F10: do graffiti composites repeat like personal names (Tamil-Brahmi) or like emblems?"""
import json,csv,re,collections as C
g=json.load(open('data/tn_graffiti_sequences.json'))
G=[(k.split('-')[0],' '.join(v)) for k,v in g.items() if v]
T=[]
for r in csv.DictReader(open('data/tamili_potsherds_all.csv')):
    m=re.search(r'\b(?:RC)?[A-Z]{1,3}W\b (.+)$',r['rest'])
    if not m: continue
    lat=re.split(r'[஀-௿]',m[1])[0]           # cut before Tamil script
    lat=re.sub(r'[\[\]().\-]','',lat).strip().lower()
    if len(lat)>=3: T.append((r['site'],lat))
def stats(name,X):
    c=C.Counter(x for _,x in X); n=len(X)
    sites=C.defaultdict(set)
    for s,x in X: sites[x].add(s)
    rep=[x for x in c if c[x]>1]
    print(f"{name}: tokens {n}, types {len(c)}, type/token {len(c)/n:.2f}, "
          f"singletons {sum(1 for x in c if c[x]==1)/len(c):.0%} of types, "
          f"top-10 cover {sum(v for _,v in c.most_common(10))/n:.0%}, "
          f"types at 2+ sites {sum(1 for x in c if len(sites[x])>1)/len(c):.0%}")
    print('   top:',c.most_common(6))
stats('GRAFFITI',G); stats('TAMIL-BRAHMI',T)
# control: collapse sign variants (39.1, 39.2 -> 39) so variant spelling can't fake uniqueness
stats('GRAFFITI base-signs',[(s,' '.join(t.split('.')[0] for t in x.split())) for s,x in G])
