"""Train a logistic-regression head on frozen CLIP embeddings: strong with few images, trains in seconds on CPU.

    python -m palimpsest.training.train_probe data/labeled --out runs/script_probe.joblib
"""
import argparse
from pathlib import Path

import joblib
import numpy as np
from PIL import Image
from sklearn.linear_model import LogisticRegression

from ..data.split import assign, groups_from_manifest
from ..eval import top_k_accuracy
from ..vision.script_id import ScriptClassifier


def onnx_embedder(path: str):
    import onnxruntime
    from transformers import CLIPImageProcessor
    proc = CLIPImageProcessor.from_pretrained("openai/clip-vit-base-patch32")
    sess = onnxruntime.InferenceSession(path, providers=["CPUExecutionProvider"])

    def embed(images):
        f = sess.run(["image_embeds"], {"pixel_values": proc(images=images, return_tensors="np")["pixel_values"]})[0]
        return f / np.linalg.norm(f, axis=-1, keepdims=True)
    return embed


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("data_dir", type=Path)
    ap.add_argument("--out", type=Path, default=Path("runs/script_probe.joblib"))
    ap.add_argument("--manifest", type=Path, default=Path("data/raw/manifest.jsonl"))
    ap.add_argument("--min-images", type=int, default=10)
    ap.add_argument("--onnx", help="embed with this ONNX CLIP vision model (match the browser demo's weights)")
    a = ap.parse_args(argv)

    groups = groups_from_manifest(a.manifest)
    embed = onnx_embedder(a.onnx) if a.onnx else ScriptClassifier().embed
    X, y, split = [], [], []
    for d in sorted(a.data_dir.iterdir()):
        files = sorted(d.glob("*.jp*g"))
        if not d.is_dir() or len(files) < a.min_images:
            continue
        for p in files:
            X.append(embed([Image.open(p).convert("RGB")])[0]); y.append(d.name)
            split.append(assign(groups.get(p.stem, p.stem)))
    X, y, split = np.array(X), np.array(y), np.array(split)
    classes = sorted(set(y))
    print({s: int((split == s).sum()) for s in ("train", "val", "test")})

    def fit(mask, C):
        return LogisticRegression(C=C, max_iter=3000, class_weight="balanced").fit(X[mask], y[mask])

    def score(model, mask, k=1):
        probs = model.predict_proba(X[mask])
        return top_k_accuracy([dict(zip(model.classes_, p)) for p in probs], list(y[mask]), k)

    best_c = max([0.1, 1, 10, 100], key=lambda C: score(fit(split == "train", C), split == "val"))
    m = fit(split == "train", best_c)
    print(f"C={best_c} val top1={score(m, split == 'val'):.3f} "
          f"test top1={score(m, split == 'test'):.3f} top3={score(m, split == 'test', 3):.3f} (n={int((split == 'test').sum())})")
    final = fit(split != "test", best_c)  # refit on train+val; test stays untouched
    a.out.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"clf": final, "classes": list(final.classes_)}, a.out)
    print("saved", a.out, "classes", len(classes))


if __name__ == "__main__":
    main()
