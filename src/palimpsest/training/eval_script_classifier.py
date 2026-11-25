"""Evaluate a script classifier (zero-shot CLIP by default) on the test split of data/labeled.

    python -m palimpsest.training.eval_script_classifier data/labeled [--checkpoint runs/script_vit]
"""
import argparse
from pathlib import Path

from PIL import Image

from ..data.split import assign, groups_from_manifest
from ..eval import top_k_accuracy
from ..vision.script_id import ScriptClassifier


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("data_dir", type=Path)
    ap.add_argument("--checkpoint")
    ap.add_argument("--probe", help="CLIP-probe .joblib (trained on train+val; test stays unseen)")
    ap.add_argument("--manifest", type=Path, default=Path("data/raw/manifest.jsonl"))
    ap.add_argument("--min-images", type=int, default=10)
    ap.add_argument("--split", default="test", choices=["train", "val", "test", "all"])
    a = ap.parse_args(argv)
    groups = groups_from_manifest(a.manifest)
    clf = ScriptClassifier(a.checkpoint, probe=a.probe)
    preds, labels = [], []
    for d in sorted(a.data_dir.iterdir()):
        files = sorted(d.glob("*.jp*g"))
        if not d.is_dir() or len(files) < a.min_images:
            continue
        for p in files:
            if a.split == "all" or assign(groups.get(p.stem, p.stem)) == a.split:
                scores = clf(Image.open(p).convert("RGB"))
                preds.append({k: v for k, v in scores.items()}); labels.append(d.name)
    kept = set(labels)
    preds = [{k: v for k, v in p.items() if k in kept} for p in preds]  # restrict to scripts present
    print(f"n={len(labels)} scripts={len(kept)} top1={top_k_accuracy(preds, labels, 1):.3f} "
          f"top3={top_k_accuracy(preds, labels, 3):.3f}")


if __name__ == "__main__":
    main()
