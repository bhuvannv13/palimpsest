# Model card: script probe v0.1

- **Model**: logistic-regression head on frozen `openai/clip-vit-base-patch32` image embeddings (`models/script_probe.joblib`, trained by `palimpsest.training.train_probe`). 13 scripts: cuneiform, Egyptian hieroglyphs, Linear B, Greek, Latin, Brahmi, Tamil-Brahmi, Tamil, Hebrew, runic, ogham, Irish (Insular), oracle-bone. Sanskrit (Devanagari) had only 3 images and is not covered.
- **Training data**: 428 images from `data/raw/manifest.jsonl`, all CC0, public domain or CC BY (Met, Cleveland, Wikimedia Commons). Attribution in `data/raw/ATTRIBUTION.md`. Open track only; no NC or SA data.
- **Split**: group-aware by object title (`palimpsest.data.split`): train 360 / val 40 / test 28. The head was refit on train+val; the test set was never used for fitting or for choosing C.
- **Results (test, n=28)**: top-1 89%, top-3 96%. Zero-shot CLIP on the same split: 68% / 86%.
- **Caveats, please read**
  - The test set is tiny: one image is 3.6 points, so the confidence interval is wide.
  - Labels are weak (derived from the search query) and unreviewed; some may be wrong.
  - The images are museum and Wikimedia photographs, mostly clean and well lit. Performance on field photos, worn stone, or palm leaf is unmeasured and probably lower.
  - Scripts with few images (Linear B 15, runic 15, ogham 14) have the least reliable estimates.
- **Intended use**: triage aid for specialists. Not for authentication, valuation or locating sites.
