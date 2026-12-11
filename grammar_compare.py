"""Step 1: do TN graffiti sequences have Indus-like order rules? Compare with Indus texts. Control: shuffle within each text."""
import json, collections as C, random, math
G = [tuple(s.split('.')[0] for s in v) for v in json.load(open('data/tn_graffiti_sequences.json')).values() if len(v) >= 2]
d = json.load(open('data/paragorth_Indus-/data/derived/merged-corpus-reading-order.json'))
I = [tuple(x['seq']) for x in d if 2 <= len(x['seq']) <= 6 and 0 not in x['seq']]

def ent(c):
    n = sum(c.values()); return -sum(v / n * math.log2(v / n) for v in c.values())
def stats(T):
    first = C.Counter(t[0] for t in T); last = C.Counter(t[-1] for t in T); allc = C.Counter(x for t in T for x in t)
    pairs = C.Counter((t[i], t[i + 1]) for t in T for i in range(len(t) - 1))
    fwd = sum(1 for (a, b), c in pairs.items() if pairs.get((b, a), 0) == 0 and a != b and c >= 3)
    sym = sum(1 for (a, b), c in pairs.items() if pairs.get((b, a), 0) > 0 and a != b and c >= 3)
    return {"H(first)/H(all)": ent(first) / ent(allc), "H(last)/H(all)": ent(last) / ent(allc),
            "one-way pairs share": fwd / max(1, fwd + sym)}
def report(name, T):
    r = stats(T); random.seed(0)
    ctrl = [stats([tuple(random.sample(t, len(t))) for t in T]) for _ in range(100)]
    print(f"\n{name}: {len(T)} texts, {len(set(x for t in T for x in t))} signs")
    for k in r:
        vals = [c[k] for c in ctrl]; m = sum(vals) / len(vals); sd = (sum((v - m) ** 2 for v in vals) / len(vals)) ** .5 or 1e-9
        print(f"  {k}: real {r[k]:.3f}  shuffled {m:.3f}  z={(r[k] - m) / sd:+.1f}")
report("TN graffiti", G); report("Indus (all objects, 2-6 signs)", I)
print("\ntop graffiti signs:", C.Counter(x for t in G for x in t).most_common(8))
print("top graffiti last:", C.Counter(t[-1] for t in G).most_common(5), " first:", C.Counter(t[0] for t in G).most_common(5))
