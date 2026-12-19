# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, collections
r=list(csv.DictReader(open('data/world-languages.csv')))
sp=[x for x in r if x['category']=='Spoken L1 Language']
c=collections.Counter(x['endangerment'] or 'n/a' for x in sp); print(len(r), len(sp), c)
print(collections.Counter(x['macroarea'] for x in sp).most_common(3), sum(x['family']=='Isolate' for x in sp))
f=list(csv.DictReader(open('data/language-families.csv'))); print([(x['family'], x['languages']) for x in f[:3]])
PY
```

Expected: 8,623 language-level entries; 7,685 spoken L1; assessed 7,674: not endangered 2,620 (34%), threatened 1,598 + shifting 1,769 + moribund 419 + nearly extinct 296 = 4,082 (53%), extinct 972 (13%). Africa 2,208, Papunesia 2,131, Eurasia 1,743. Isolates 183. Atlantic-Congo 1,409, Austronesian 1,280, Indo-European 587 ((1,409+1,280)/7,685 = 35%).
