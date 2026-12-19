"""Build data/world-languages.csv and data/language-families.csv from Glottolog's CLDF tables in archive/raw/.
    python3 scripts/build.py        (standard library only; run scripts/fetch.sh first)

world-languages.csv: one row per Glottolog languoid of level "language", with its top-level family (or "isolate"),
category (spoken L1 language, sign language, pidgin, ...), agglomerated endangerment status (AES), macroarea,
coordinates, countries and ISO 639-3 code. language-families.csv: languages per top-level family and endangerment.
Stops if the release has fewer than 8,000 languages or a language's family id is not a known family.
"""
import collections, csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "archive" / "raw"


def fail(msg):
    raise SystemExit(f"build: {msg}")


langs = list(csv.DictReader(open(RAW / "languages.csv", newline="", encoding="utf-8")))
names = {r["ID"]: r["Name"] for r in langs}
codes = {r["ID"]: r["Name"] for r in csv.DictReader(open(RAW / "codes.csv", newline="", encoding="utf-8"))}
vals = collections.defaultdict(dict)
for r in csv.DictReader(open(RAW / "values.csv", newline="", encoding="utf-8")):
    if r["Parameter_ID"] in ("category", "aes"):
        vals[r["Language_ID"]][r["Parameter_ID"]] = codes.get(r["Code_ID"], r["Value"])
out = []
for r in langs:
    if r["Level"] != "language":
        continue
    fam = r["Family_ID"]
    if fam and fam not in names:
        fail(f"{r['ID']}: unknown family {fam}")
    out.append({"glottocode": r["ID"], "name": r["Name"], "family": names[fam] if fam else "Isolate", "family_glottocode": fam,
                "category": vals[r["ID"]].get("category", ""), "endangerment": vals[r["ID"]].get("aes", ""),
                "macroarea": r["Macroarea"], "latitude": r["Latitude"], "longitude": r["Longitude"],
                "countries": r["Countries"], "iso639_3": r["ISO639P3code"]})
if len(out) < 8000:
    fail(f"only {len(out)} languages")
out.sort(key=lambda r: r["name"])
with open(ROOT / "data" / "world-languages.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(out)
LEVELS = ["not endangered", "threatened", "shifting", "moribund", "nearly extinct", "extinct"]
fam = collections.defaultdict(collections.Counter)
for r in out:
    if r["category"] == "Spoken L1 Language":
        fam[(r["family"], r["family_glottocode"])][r["endangerment"] or "not assessed"] += 1
rows = sorted(({"family": k[0], "family_glottocode": k[1], "languages": sum(c.values()),
                **{l.replace(" ", "_"): c[l] for l in LEVELS + ["not assessed"]}} for k, c in fam.items()), key=lambda r: -r["languages"])
with open(ROOT / "data" / "language-families.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(f"data/world-languages.csv: {len(out)} languages; language-families.csv: {len(rows)} families")
