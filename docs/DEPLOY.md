# Deployment

## Hugging Face Spaces (free CPU tier)
1. Create a Space (SDK: Gradio) under your account and add it as a git remote.
2. Add this front matter at the top of `README.md` in the Space copy:
   ```
   ---
   title: Palimpsest
   sdk: gradio
   app_file: app.py
   ---
   ```
3. Put the trained head at `models/script_probe.joblib` (small file) and push.
4. Add `ANTHROPIC_API_KEY` as a Space **secret** (never commit it).
Cold start downloads OWLv2 and CLIP (about 1 GB); expect a slow first request on CPU.

## Docker (any host)
```bash
docker build -t palimpsest .
docker run -p 7860:7860 -e ANTHROPIC_API_KEY palimpsest
```

## Before going public
- Keep the "research aid, verify with an expert" banner.
- EXIF is stripped before analysis and temporary upload copies are purged; do not add logging of images.
- Ship only models trained on the open track (see `docs/DATASETS.md`).
