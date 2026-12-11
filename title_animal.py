"""Do seal 'title' (last sign) and the seal animal go together more than chance? Do titles differ by city?
Data: merged ICIT-based corpus (paragorth/Indus-, MIT). Control: permute animal labels / site labels 2000x."""
import json, collections as C, random, math
d = json.load(open('data/paragorth_Indus-/data/derived/merged-corpus-reading-order.json'))
S = [x for x in d if x['type'].startswith('SEAL') and len(x['seq']) >= 2]
print("symbols:", C.Counter(x['symbol'] for x in S).most_common(10))

def mi(pairs):
    n = len(pairs); a = C.Counter(p[0] for p in pairs); b = C.Counter(p[1] for p in pairs); ab = C.Counter(pairs)
    return sum(c / n * math.log((c * n) / (a[x] * b[y])) for (x, y), c in ab.items())

def test(label, key):
    P = [(x['seq'][-1], key(x)) for x in S if key(x)]
    keep = {s for s, c in C.Counter(p[0] for p in P).items() if c >= 10}
    P = [p for p in P if p[0] in keep]
    obs = mi(P); random.seed(0); labs = [p[1] for p in P]; null = []
    for _ in range(2000):
        random.shuffle(labs); null.append(mi(list(zip([p[0] for p in P], labs))))
    m = sum(null) / len(null); sd = (sum((v - m) ** 2 for v in null) / len(null)) ** .5
    print(f"{label}: n={len(P)} MI={obs:.3f} null={m:.3f}±{sd:.3f}  z={(obs - m) / sd:.1f}  p={sum(v >= obs for v in null) / 2000:.4f}")
    return P

P = test("title vs animal", lambda x: x['symbol'] or None)
test("title vs city (Harappa/Mohenjo-daro)", lambda x: x['site'] if x['site'] in ('Harappa', 'Mohenjo-daro') else None)
# strongest title-animal pairs
ab = C.Counter(P); a = C.Counter(p[0] for p in P); b = C.Counter(p[1] for p in P); n = len(P)
lift = sorted(((c / (a[s] * b[y] / n), s, y, c) for (s, y), c in ab.items() if c >= 5), reverse=True)[:8]
for l, s, y, c in lift: print(f"  title {s} + {y}: {c} seals, {l:.1f}x chance")
