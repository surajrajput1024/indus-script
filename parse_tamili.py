"""Parse Appendix I (list of Tamil-Brahmi inscribed potsherds) into CSV: site, catalogue no, year, context, depth, ware, reading."""
import re, csv
L = open('data/tn_books/potsherds_full.txt').read().split('\n')
a = next(i for i, l in enumerate(L) if l.strip() == 'List of Tamiḻi inscribed potsherds' and i > 17000)
b = next(i for i, l in enumerate(L) if i > a and 'Appendix-II' in l)
row = re.compile(r'^(\d+) (\S+(?: \S+)?) (?:App\.)?Plate-?\s?\d+\S* (\S+-TU-\S+) (\d{4}|-) (.*?) (BRW|RCBRW|RSW|BSW|RCRW|RW|BW|RCW|GW|\S*W) (.+)$')
out = []
for l in L[a:b]:
    m = row.match(l.strip())
    if m: out.append(m.groups())
with open('data/tamili_potsherds.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['sno', 'site', 'cat', 'year', 'context_depth', 'ware', 'reading']); w.writerows(out)
import collections as C
print(len(out), "rows"); print(C.Counter(r[1] for r in out).most_common(10)); print(out[:3])
