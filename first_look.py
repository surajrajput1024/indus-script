"""First look at the 1979 Indus corpus: sign counts, common pairs, start/end signs."""
import csv, collections
rows = list(csv.DictReader(open('data/koskenni_indus/digitized/corpus_inscriptions.tsv'), delimiter='\t'))
texts = []
for r in rows:
    for seg in r['text'].split('/'):
        s = seg.split()
        if s: texts.append(s)
signs = collections.Counter(x for t in texts for x in t)
pairs = collections.Counter((t[i], t[i+1]) for t in texts for i in range(len(t)-1))
first = collections.Counter(t[0] for t in texts); last = collections.Counter(t[-1] for t in texts)
lens = collections.Counter(len(t) for t in texts)
print(f"inscriptions {len(rows)}, text lines {len(texts)}, sign tokens {sum(signs.values())}, distinct signs {len(signs)}")
print("signs used once:", sum(1 for v in signs.values() if v == 1))
print("top signs:", signs.most_common(10))
print("top pairs:", pairs.most_common(8))
print("top first signs:", first.most_common(5)); print("top last signs:", last.most_common(5))
print("length distribution:", sorted(lens.items())[:12])
