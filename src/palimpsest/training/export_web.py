"""Export the CLIP probe (plus script names and note mapping) as JSON for the browser demo in web/.

    python -m palimpsest.training.export_web models/script_probe.joblib web/probe.json
"""
import json
import sys

import joblib

from ..config import KNOWLEDGE_FILE, SCRIPTS


def export(probe: dict) -> dict:
    clf, classes = probe["clf"], list(probe["classes"])
    return {"classes": classes,
            "coef": [[round(float(v), 5) for v in row] for row in clf.coef_],
            "intercept": [round(float(v), 5) for v in clf.intercept_],
            "names": {k: SCRIPTS[k].name for k in classes},
            "notes": {k: KNOWLEDGE_FILE[k] for k in classes}}


def main(argv=None):
    src, dst = argv or sys.argv[1:3]
    with open(dst, "w", encoding="utf-8") as f:
        json.dump(export(joblib.load(src)), f, separators=(",", ":"))


if __name__ == "__main__":
    main()
