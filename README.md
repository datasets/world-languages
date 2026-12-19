Half of the world's spoken languages are endangered and one in eight is already extinct. Every language Glottolog catalogues, about 7,700 spoken languages plus sign languages and pidgins, with family, location and endangerment. From Glottolog 5.4 (Max Planck Institute for Evolutionary Anthropology), updated monthly with any new Glottolog release.

## What stands out

- **Only a third are safe.** Of 7,674 spoken languages with an endangerment rating, 2,620 (34%) are not endangered; 4,082 (53%) are threatened, shifting, moribund or nearly extinct; 972 (13%) are extinct.
- **Two families hold a third of all languages.** Atlantic-Congo (1,409 spoken languages, including Swahili, Yoruba and Zulu) and Austronesian (1,280, from Madagascar to Hawaii) are far larger than Indo-European (587).
- **Africa and the New Guinea region are the most diverse.** 2,208 documented spoken languages are in Africa and 2,131 in Papunesia (New Guinea, the Pacific, Indonesia and the Philippines), more than in all of Eurasia (1,743). 183 are isolates with no known relatives.

## Data

### data/world-languages.csv

One row per language-level entry in Glottolog (8,623): glottocode, name, top-level family, category (7,685 spoken L1 languages; also sign languages, pidgins, mixed and artificial languages, speech registers, unattested and unclassifiable languages, and bookkeeping entries), endangerment status, macroarea, coordinates, countries and ISO 639-3 code.

### data/language-families.csv

One row per top-level family (and one for all isolates): number of spoken languages and how many are in each endangerment status.

## Caveats

- **What counts as a language** is Glottolog's judgement, based on mutual intelligibility; other catalogues (e.g. Ethnologue) count about 7,000-7,200 living languages.
- **Endangerment** is Glottolog's Agglomerated Endangerment Status, which combines several sources; "shifting" means the parents' generation still speaks it but no longer passes it on to children.
- **Extinct languages are included**, so counts are of documented languages, not living ones.

## Source and licence

Source: Hammarström, Harald, Forkel, Robert, Haspelmath, Martin and Bank, Sebastian. 2026. Glottolog 5.4. Leipzig: Max Planck Institute for Evolutionary Anthropology (https://glottolog.org; doi:10.5281/zenodo.24101243), from the CLDF release v5.4 (https://github.com/glottolog/glottolog-cldf), downloaded 19 December 2026.

Licence: Creative Commons Attribution 4.0 (CC BY 4.0). Please cite Glottolog as above.

## Upkeep

Updated monthly: a GitHub Actions workflow (`.github/workflows/update.yml`) checks for a new release each month, rebuilds the CSVs and commits them after the data gate passes.
