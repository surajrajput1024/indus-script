"""Parse TN graffiti concordance (Rajan & Sivanantham, TNSDA 2026, ch.6) into one sign sequence per sherd."""
import re, json, collections as C
L = open('data/tn_books/potsherds_full.txt').read().split('\n')
cat_re = re.compile(r'^([A-Z()]+(?:-[A-Z()]+)?-G-\d+)$')
seq_re = re.compile(r'^\s*((?:\d+\.\d+\s+)*)(\d+\.\d+C?)\s*$')
seqs = C.defaultdict(C.Counter); i = 0; pend = ''
while i < len(L):
    s = L[i].strip()
    if re.fullmatch(r'[A-Z()]+-', s) and i + 1 < len(L): s = s + L[i + 1].strip(); i += 1  # wrapped cat no
    m = cat_re.match(s)
    if m:
        j = i + 1
        lig = False
        while j < len(L) and L[j].strip() in ('Ligature', ''):
            lig = lig or L[j].strip() == 'Ligature'; j += 1
        toks = L[j].split() if j < len(L) else []
        if toks and all(re.fullmatch(r'\d+\.\d+C?', t) for t in toks):
            body = toks[:-1] if toks[-1].endswith('C') else toks
            if body: seqs[m.group(1)][tuple(body)] += 1
        i = j
    i += 1
out = {k: list(v.most_common(1)[0][0]) for k, v in seqs.items()}
json.dump(out, open('data/tn_graffiti_sequences.json', 'w'), indent=0)
sites = C.Counter(k.split('-G-')[0] for k in out)
lens = C.Counter(len(v) for v in out.values())
print("sherds with sequences:", len(out)); print("sites:", sites.most_common(12)); print("lengths:", sorted(lens.items()))
print("examples:", list(out.items())[:5])
