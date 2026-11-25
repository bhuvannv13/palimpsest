"""Collect a first license-clean, weakly labelled image set across all scripts.

    python -m palimpsest.data.build --per-query 30
Labels are weak (they come from the search query) and must be reviewed, e.g. in LabelMe.
"""
import argparse
from pathlib import Path

from .collect import main as collect

QUERIES: dict[str, list[tuple[str, str]]] = {
    "cuneiform": [("met", "cuneiform tablet"), ("commons", "cuneiform tablet"), ("cleveland", "cuneiform")],
    "egyptian_hieroglyphs": [("met", "hieroglyphs stela"), ("commons", "hieroglyphic inscription")],
    "linear_b": [("commons", "Linear B tablet")],
    "greek": [("commons", "Greek inscription stone"), ("commons", "Greek papyrus")],
    "latin": [("commons", "Latin inscription stone"), ("commons", "medieval Latin manuscript page")],
    "brahmi": [("commons", "Brahmi inscription"), ("commons", "Ashoka edict")],
    "sanskrit_devanagari": [("commons", "Sanskrit manuscript Devanagari")],
    "hebrew": [("commons", "Hebrew manuscript"), ("commons", "Dead Sea Scroll")],
    "runic": [("commons", "runestone inscription")],
    "ogham": [("commons", "ogham stone")],
    "tamil_brahmi": [("commons", "Tamil Brahmi inscription")],
    "tamil": [("commons", "Tamil inscription Brihadisvara"), ("commons", "Tamil palm leaf manuscript")],
    "irish_insular": [("commons", "Book of Kells"), ("commons", "Irish manuscript Insular script")],
    "oracle_bone": [("commons", "oracle bone inscription")],
}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-query", type=int, default=30)
    ap.add_argument("--out", type=Path, default=Path("data/raw"))
    args = ap.parse_args(argv)
    for script, jobs in QUERIES.items():
        for source, query in jobs:
            print(f"[{script}] {source}: {query}", flush=True)
            try:
                collect(["--source", source, "--query", query, "--limit", str(args.per_query),
                         "--out", str(args.out), "--script", script, "--download"])
            except Exception as e:  # keep going; one flaky source shouldn't stop the build
                print("  skipped:", e, flush=True)


if __name__ == "__main__":
    main()
