"""LabelMe round-trip: pre-annotate with the detector, review in LabelMe, export COCO / classification folders.

    python -m palimpsest.data.labelme_io preannotate data/raw/images
    labelme data/raw/images            # correct boxes and labels by hand
    python -m palimpsest.data.labelme_io coco data/raw/images data/coco.json
    python -m palimpsest.data.labelme_io folders data/raw/manifest.jsonl data/labeled
"""
import argparse
import json
import shutil
from pathlib import Path

from PIL import Image

from . import manifest


def write_labelme(image_path: Path, detections) -> Path:
    """Write <image>.json with rectangle shapes. Only the pixel size is stored, never EXIF."""
    w, h = Image.open(image_path).size
    shapes = [{"label": d.label, "points": [[d.box[0], d.box[1]], [d.box[2], d.box[3]]], "group_id": None,
               "shape_type": "rectangle", "flags": {}, "description": f"auto {d.score:.2f}"} for d in detections]
    out = image_path.with_suffix(".json")
    out.write_text(json.dumps({"version": "5.5.0", "flags": {}, "shapes": shapes, "imagePath": image_path.name,
                               "imageData": None, "imageHeight": h, "imageWidth": w}, indent=1), encoding="utf-8")
    return out


def labelme_to_coco(json_dir: Path) -> dict:
    cats: dict[str, int] = {}
    images, anns = [], []
    for jp in sorted(json_dir.glob("*.json")):
        d = json.loads(jp.read_text(encoding="utf-8"))
        if "shapes" not in d:
            continue
        iid = len(images) + 1
        images.append({"id": iid, "file_name": d["imagePath"], "width": d["imageWidth"], "height": d["imageHeight"]})
        for s in d["shapes"]:
            xs, ys = [p[0] for p in s["points"]], [p[1] for p in s["points"]]
            x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
            cid = cats.setdefault(s["label"], len(cats) + 1)
            anns.append({"id": len(anns) + 1, "image_id": iid, "category_id": cid, "bbox": [x0, y0, x1 - x0, y1 - y0],
                         "area": (x1 - x0) * (y1 - y0), "iscrowd": 0})
    return {"images": images, "annotations": anns,
            "categories": [{"id": i, "name": n} for n, i in cats.items()]}


def build_folders(manifest_path: Path, out_dir: Path) -> dict[str, int]:
    """Copy downloaded images into out_dir/<script>/ using the weak labels in the manifest."""
    counts: dict[str, int] = {}
    for r in manifest.load(manifest_path):
        if r.script and r.local_path and Path(r.local_path).exists():
            dest = out_dir / r.script
            dest.mkdir(parents=True, exist_ok=True)
            shutil.copy(r.local_path, dest / Path(r.local_path).name)
            counts[r.script] = counts.get(r.script, 0) + 1
    return counts


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("preannotate"); p.add_argument("image_dir", type=Path)
    c = sub.add_parser("coco"); c.add_argument("json_dir", type=Path); c.add_argument("out", type=Path)
    f = sub.add_parser("folders"); f.add_argument("manifest", type=Path); f.add_argument("out", type=Path)
    a = ap.parse_args(argv)
    if a.cmd == "preannotate":
        from ..vision.detector import ZeroShotDetector
        det = ZeroShotDetector()
        for img in sorted(a.image_dir.glob("*.jp*g")):
            if not img.with_suffix(".json").exists():  # never overwrite human labels
                write_labelme(img, det(Image.open(img).convert("RGB")))
    elif a.cmd == "coco":
        a.out.write_text(json.dumps(labelme_to_coco(a.json_dir)), encoding="utf-8")
    else:
        print(build_folders(a.manifest, a.out))


if __name__ == "__main__":
    main()
