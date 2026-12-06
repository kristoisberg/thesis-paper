#!/usr/bin/env python3
"""Compare the validation scoring rules using preserved notebook outputs."""

import argparse
import csv
import json
import sys
from io import StringIO
from pathlib import Path

import numpy as np
import pandas as pd

from localisation_robustness import KEYS, event_counts, grouped_intervals, interval_iou


MODELS = {
    "gpt5": "GPT-5.2",
    "glm5": "GLM-5",
    "opus": "Claude Opus 4.5",
    "oss": "gpt-oss-120B",
}
PROMPTS = {
    "zs": "Zero-Shot",
    "fs": "Few-Shot",
    "cot": "Chain-of-Thought",
    "tot": "Tree-of-Thought-inspired",
}
THRESHOLD = 0.50
METRICS = ("precision", "recall", "f1")


def spans(frame):
    frame = frame[KEYS + ["Line from", "Line to"]].copy()
    for column in KEYS:
        frame[column] = frame[column].str.strip()
    frame["Antipattern"] = (
        frame["Antipattern"]
        .replace({"Beware of the Unknown": "Fear of the Unknown"})
        .str.replace("’", "'", regex=False)
    )
    return frame.astype({"Line from": int, "Line to": int})


def stored_table(cell):
    html = next(
        output["data"]["text/html"]
        for output in cell["outputs"]
        if "text/html" in output.get("data", {})
    )
    return pd.read_html(StringIO("".join(html)))[0]


def weighted_scores(predicted_matches, reference_matches, predicted, reference):
    precision = predicted_matches / np.maximum(predicted, 1)
    recall = reference_matches / np.maximum(reference, 1)
    denominator = precision + recall
    f1 = np.divide(2 * precision * recall, denominator,
                   out=np.zeros_like(precision), where=denominator > 0)
    return np.average([precision, recall, f1], axis=1, weights=reference)


def separate_overlap_scores(reference, predictions, classes):
    references_by_key = grouped_intervals(reference)
    predictions_by_key = grouped_intervals(predictions)
    counts = np.zeros((len(classes), 4), dtype=int)
    class_index = {name: index for index, name in enumerate(classes)}
    for key in sorted(references_by_key.keys() | predictions_by_key.keys()):
        references = references_by_key.get(key, [])
        predicted = predictions_by_key.get(key, [])
        overlaps = np.array(
            [[interval_iou(r, p) >= THRESHOLD for p in predicted] for r in references],
            dtype=bool,
        ).reshape(len(references), len(predicted))
        counts[class_index[key[2]]] += (
            overlaps.any(axis=0).sum(), overlaps.any(axis=1).sum(),
            len(predicted), len(references),
        )
    return weighted_scores(*counts.T)


def compare_runs(study):
    reference = spans(pd.read_csv(study / "datasets/validation-set.csv"))
    if len(reference) != 581:
        raise ValueError(f"Expected 581 validation references, found {len(reference)}")

    for model_key, model in MODELS.items():
        for prompt_key, prompt in PROMPTS.items():
            notebook = study / "scripts/backups" / (
                f"09-evaluate-prompting-strategy-{model_key}-{prompt_key}.ipynb"
            )
            cells = json.loads(notebook.read_text())["cells"]
            predictions = spans(stored_table(cells[8]))
            metrics = stored_table(cells[9]).set_index("Antipattern")
            reported = metrics.loc["WEIGHTED AVERAGE"]
            if len(predictions) != reported["Pred Count"] or len(reference) != reported["Support (GT Count)"]:
                raise ValueError(f"Stored row counts do not match {notebook.name}")

            _, classes, counts = event_counts(reference, predictions, THRESHOLD)
            historical = separate_overlap_scores(reference, predictions, classes)
            if not np.array_equal(historical.round(4), reported[["Precision", "Recall", "F1-Score"]].astype(float)):
                raise ValueError(f"Historical metrics do not reproduce for {notebook.name}")

            tp, fp, fn = counts.sum(axis=0).T
            one_to_one = weighted_scores(tp, tp, tp + fp, tp + fn)
            yield (model, prompt, len(reference), len(predictions),
                   *(f"{value:.8f}" for value in (*historical, *one_to_one)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("study", type=Path, help="Checkout of the frozen study materials")
    rows = list(compare_runs(parser.parse_args().study))
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("model", "prompt", "references", "predictions",
                     *(f"{rule}_{metric}" for rule in ("separate_overlap", "one_to_one")
                       for metric in METRICS)))
    writer.writerows(rows)


if __name__ == "__main__":
    main()
