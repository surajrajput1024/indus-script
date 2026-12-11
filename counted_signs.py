"""Which graffiti base signs co-occur with the stroke-number sign 39 (and 45 double line) more than chance?"""
import json, collections as C, random
G = [tuple(s.split('.')[0] for s in v) for v in json.load(open('data/tn_graffiti_sequences.json')).values()]
NUM = {'39', '45'}
withnum = C.Counter(); total = C.Counter()
for t in G:
    signs = set(t) - NUM; has = bool(set(t) & NUM)
    for s in signs:
        total[s] += 1; withnum[s] += has
base = sum(1 for t in G if set(t) & NUM) / len(G)
print(f"share of sherds with a stroke number: {base:.0%}")
rows = []
for s, n in total.items():
    if n < 15: continue
    # permutation: random draw of n sherds
    k = withnum[s]; p = sum(1 for _ in range(2000) if sum(random.random() < base for _ in range(n)) >= k) / 2000
    rows.append((k / n, s, n, k, p))
for r, s, n, k, p in sorted(rows, reverse=True):
    print(f"sign {s:>3}: counted on {k}/{n} = {r:.0%}  p(>=)={p:.3f}")
