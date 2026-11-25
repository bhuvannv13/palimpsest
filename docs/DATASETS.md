# Candidate datasets (researched 2026-11-15)

**Nothing here is ingested yet.** Statuses reflect what the public landing pages said when checked. Confirm the license on the source page (and, for image sets, per holding institution) before use, then record the result below and in `DATA_POLICY.md`.

| Dataset | Script / content | License found | Status |
|---|---|---|---|
| [MaiCuBeDa Hilprecht](https://b2find.eudat.eu/dataset/e5267bd9-9171-5f3a-9182-87369b494998) (Mainz/Halle) | Cuneiform, annotated 3D-rendering benchmark | CC BY-SA 4.0 (per B2FIND listing) | Excluded by default (share-alike); usable only if we accept SA on derived data |
| [Williams et al., Persepolis/Elamite tablets](https://arxiv.org/abs/2306.01268) | ~5,000 tablet photos, ~100k sign boxes | Paper is CC BY; **dataset license not stated** | Ask authors for dataset terms |
| [CompVis cuneiform sign detection](https://github.com/compvis/cuneiform-sign-detection-dataset) | Neo-Assyrian annotations referencing CDLI images | **None stated** | Do not ingest until clarified; images live on CDLI under its own terms |
| [Hell-Date (Basel)](https://zenodo.org/records/15830980) | 194 Hellenistic papyrus images | CC BY-NC 4.0 overall; per-collection (CC0 Turin, PD1.0 Ann Arbor/Hamburg/St. Louis, PD British Library, CC BY Cologne) | Whole set excluded (NC); only the CC0/PD/CC BY holdings could be fetched directly from their archives |
| [CREMMA Medieval LAT](https://www.github.com/HTR-United/CREMMA-Medieval-LAT) | Latin manuscripts, 7,274 GT lines | **None stated on page** | Check repo LICENSE / Zenodo record |
| HTRomance (HTR-United) | Medieval Italian HTR | CC BY 4.0 (repo tag) | Candidate for HTR experiments |
| AKU-PAL | Hieratic palaeography | Per-image (some CC BY 4.0) | Per-image check; not bulk |
| Open-EpiHub catalogue | Brahmi, runic, Linear B resources | Varies | Browse and filter for open access |
| eBL (Electronic Babylonian Library) | Transliterated cuneiform corpus + API | Not confirmed | Ask maintainers |
| Bessarion, GRK-Papyri (Basel), AL-PUB, HLA hieroglyph layout set | Greek inscriptions/papyri, hieroglyphs | Not confirmed / HLA is gated | Verify or request access |
| 158,946-crop cuneiform sign set | Cuneiform signs | CC BY-NC 4.0 | **Rejected** (NC) |

## Takeaways
- Few image sets are cleanly CC0/CC BY. Annotations are often open while photos stay with museums, so expect to **combine open annotations with images fetched from the holding institution under its own terms**.
- Sign-level cuneiform data is the best-covered area; hieroglyphs, Linear B, Brahmi, runic and ogham image data is thin. That is where specialist partnerships help most.

## Outcomes of outreach
- **LMU (Prof. Jimenez), replied 2026-11-17:** eBL transliterations are CC BY-NC-SA 4.0; pointed us to the JOHD sign-image set (CC BY-NC 4.0). Both recorded above as research-only. We replied with a short licence audit and asked for any CC0 / CC BY collections.
- **Mainz (i3mainz), DIAS Dublin, Basel:** no reply as of 2026-11-25. One polite follow-up is allowed after about 10 working days (around 2026-12-01), then stop.

## Two-track policy
1. **Open track (published models and data):** only CC0, public domain and CC BY items. This is what `palimpsest.data.collect` enforces.
2. **Research-only track (local experiments, nothing redistributed):** NC and SA data may be used under their own terms for non-commercial research, but trained weights are not published under MIT. Do not mix the tracks in one checkpoint.
