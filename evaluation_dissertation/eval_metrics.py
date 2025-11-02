#!/usr/bin/env python3
"""
Evaluate ScamFerret JSON outputs against expected labels from a folder layout like:

<base_dir>/evaluation_dissertation/<model>/balanced/
    legitimate_websites/<subset>/.../*.json   # expected result=False
    scam_websites/<subset>/.../*.json         # expected result=True

Examples:
    python eval_metrics.py --base /path/to/evaluation_diss/gpt-5-mini_results/balanced --subset new_dataset
    python eval_metrics.py --base . --recursive

"""
import argparse
import json
import re
from pathlib import Path
from typing import Dict, Tuple, List

# ---------- Robust utilities ----------

BOOL_STR = {"true": True, "false": False}

def try_load_json(p: Path) -> Dict:
    """Load JSON, attempting some light repairs (strip BOM, fix trailing commas)."""
    raw = p.read_text(encoding="utf-8", errors="ignore")
    # Remove BOMs that sometimes sneak into strings
    raw = raw.replace("\ufeff", "")
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        # try to remove trailing commas before } or ]
        repaired = re.sub(r",(\s*[}\]])", r"\1", raw)
        try:
            return json.loads(repaired)
        except Exception:
            # last resort: wrap in {}, then try to find "result = True/False" in the text
            return {"__raw__": raw}

RESULT_PATTERNS = [
    re.compile(r'"result"\s*:\s*(true|false)', re.IGNORECASE),
    re.compile(r"result\s*=\s*(True|False)", re.IGNORECASE),
]

def extract_result(obj: Dict) -> Tuple[bool, bool]:
    """
    Extract boolean prediction.
    Returns (found, value). found=False if not found.
    """
    # direct field
    if isinstance(obj, dict):
        # exact boolean
        if "result" in obj and isinstance(obj["result"], bool):
            return True, obj["result"]
        # boolean-like string
        if "result" in obj and isinstance(obj["result"], str) and obj["result"].strip().lower() in BOOL_STR:
            return True, BOOL_STR[obj["result"].strip().lower()]
        # nested under analysis maybe
        for k, v in obj.items():
            if isinstance(v, dict) and "result" in v and isinstance(v["result"], (bool, str)):
                val = v["result"]
                if isinstance(val, bool):
                    return True, val
                if isinstance(val, str) and val.strip().lower() in BOOL_STR:
                    return True, BOOL_STR[val.strip().lower()]
        # llm_response text search
        if "llm_response" in obj and isinstance(obj["llm_response"], str):
            text = obj["llm_response"]
            for pat in RESULT_PATTERNS:
                m = pat.search(text)
                if m:
                    grp = m.group(1)
                    if grp.lower() in BOOL_STR:
                        return True, BOOL_STR[grp.lower()]
                    return True, grp.lower() == "true"
    # fall back to raw text search
    raw = obj.get("__raw__", "")
    for pat in RESULT_PATTERNS:
        m = pat.search(raw)
        if m:
            grp = m.group(1)
            if grp.lower() in BOOL_STR:
                return True, BOOL_STR[grp.lower()]
            return True, grp.lower() == "true"
    return False, False

# ---------- Metrics ----------

def confusion_counts(y_true: List[int], y_pred: List[int]) -> Dict[str, int]:
    tp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 1)
    tn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 0)
    fp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 1)
    fn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 0)
    return {"TP": tp, "TN": tn, "FP": fp, "FN": fn}

def safe_div(n, d):
    return n / d if d else 0.0

def compute_metrics(counts: Dict[str, int]) -> Dict[str, float]:
    tp, tn, fp, fn = counts["TP"], counts["TN"], counts["FP"], counts["FN"]
    acc = safe_div(tp + tn, tp + tn + fp + fn)
    prec = safe_div(tp, tp + fp)
    rec = safe_div(tp, tp + fn)        # recall (sensitivity) for positive class (scam=True)
    f1 = safe_div(2 * prec * rec, (prec + rec)) if (prec + rec) else 0.0
    # specificity for the negative class (legitimate=False)
    spec = safe_div(tn, tn + fp)
    return {
        "accuracy": acc,
        "precision_pos": prec,
        "recall_pos": rec,
        "f1_pos": f1,
        "specificity_neg": spec,
    }

# ---------- Collection ----------

def collect_files(base: Path, subset: str = None) -> Tuple[List[Path], List[int]]:
    """
    Walk the 'balanced' folder and return list of JSON files and labels.
    Label: 1 for scam_websites (expected True), 0 for legitimate_websites (expected False).
    If subset is provided, only include that subfolder name.
    """
    X: List[Path] = []
    y: List[int] = []

    legit_root = base / "legitimate_websites"
    scam_root  = base / "scam_websites"

    def pick(folder: Path, label: int):
        if subset:
            root = folder / subset
            if not root.exists():
                return
            paths = list(root.rglob("*.json"))
        else:
            paths = list(folder.rglob("*.json"))
        for p in sorted(paths):
            X.append(p)
            y.append(label)

    if legit_root.exists():
        pick(legit_root, 0)
    if scam_root.exists():
        pick(scam_root, 1)
    return X, y

# ---------- Main ----------

def main():
    ap = argparse.ArgumentParser(description="Evaluate JSON predictions from folder structure.")
    ap.add_argument("--base", type=str, required=True,
                    help="Path to 'balanced' folder containing 'legitimate_websites' and 'scam_websites'.")
    ap.add_argument("--subset", type=str, default=None,
                    help="Optional subset folder name (e.g., 'french_cryptocurrency').")
    ap.add_argument("--verbose", action="store_true", help="Print per-file evaluation lines.")
    args = ap.parse_args()

    base = Path(args.base).expanduser()

    files, labels = collect_files(base, args.subset)
    if not files:
        print(f"No JSON files found under: {base}")
        return

    preds: List[int] = []
    bad_files: List[Path] = []

    for f in files:
        obj = try_load_json(f)
        found, val = extract_result(obj)
        if not found:
            bad_files.append(f)
            pred = 0  # default to negative if unknown; counted but flagged
        else:
            pred = 1 if val else 0
        preds.append(pred)
        if args.verbose:
            truth = "SCAM(1)" if labels[preds.__len__()-1] == 1 else "LEGIT(0)"
            print(f"[{truth}] {f} -> result={val if found else '??'}")

    counts = confusion_counts(labels, preds)
    metrics = compute_metrics(counts)

    total = len(files)
    print("\n--- Evaluation Summary ---")
    print(f"Files evaluated: {total}")
    print(f"TP: {counts['TP']}, TN: {counts['TN']}, FP: {counts['FP']}, FN: {counts['FN']}")
    print("\nMetrics (positive class = 'scam=True')")
    print(f"Accuracy:       {metrics['accuracy']:.4f}")
    print(f"Precision(+):   {metrics['precision_pos']:.4f}")
    print(f"Recall/TPR(+):      {metrics['recall_pos']:.4f}")
    print(f"F1(+):          {metrics['f1_pos']:.4f}")
    print(f"Specificity/TNR(-): {metrics['specificity_neg']:.4f}")

    if bad_files:
        print("\nWarning: Could not parse 'result' from the following files:")
        for bf in bad_files[:50]:
            print(f" - {bf}")
        if len(bad_files) > 50:
            print(f"... and {len(bad_files) - 50} more")

if __name__ == "__main__":
    main()
