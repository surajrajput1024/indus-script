"""Replicate the seal-text template (opener + unique middle + shared closer) on the Koskenniemi-Parpola 1979 corpus.
Control: same texts with signs shuffled inside each text (keeps sign counts and lengths)."""
import csv, collections as C, random
rows = list(csv.DictReader(open('data/koskenni_indus/digitized/corpus_inscriptions.tsv'), delimiter='\t'))
T = [tuple(r['text'].split()) for r in rows if r['type_code'] == '11' and '/' not in r['text'] and len(r['text'].split()) >= 3]
T = list(dict.fromkeys(T))  # drop exact duplicates (repeated seals)

def stats(texts):
    last = C.Counter(t[-1] for t in texts); first = C.Counter(t[0] for t in texts)
    top_last = sum(c for _, c in last.most_common(10)) / len(texts)
    top_first = sum(c for _, c in first.most_common(10)) / len(texts)
    mids = C.Counter(t[1:-1] for t in texts); uniq_mid = sum(1 for t in texts if mids[t[1:-1]] == 1) / len(texts)
    return top_first, top_last, uniq_mid

real = stats(T)
random.seed(1); ctrl = []
for _ in range(200):
    ctrl.append(stats([tuple(random.sample(t, len(t))) for t in T]))
mean = [sum(c[i] for c in ctrl) / len(ctrl) for i in range(3)]
print(f"seal texts (type 11, >=3 signs, deduped): {len(T)}")
for name, r, m in zip(["top-10 first signs cover", "top-10 last signs cover", "middle is unique"], real, mean):
    print(f"{name}: real {r:.1%}  shuffled {m:.1%}")
