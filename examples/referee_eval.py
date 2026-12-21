#!/usr/bin/env python3
"""Evaluate candidate flags against human-inspection labels, not foul accuracy.

Run without arguments for synthetic cases (requires the public vra package), or
pass labels.csv predictions.csv; CSV scoring uses only the standard library.
Frame IDs are trimmed before matching. Both CSVs must cover every frame.
"""

import argparse
import csv
import sys


def read_csv(path, fields, binary_field):
    with open(path, newline="", encoding="utf-8-sig") as stream:
        reader = csv.reader(stream, strict=True)
        header = next(reader, None)
        if header is None or len(header) != len(fields) or set(header) != set(fields):
            raise ValueError(f"{path}: expected columns {', '.join(fields)}")
        rows = {}
        for line in reader:
            if len(line) != len(header):
                raise ValueError(f"{path}:{reader.line_num}: blank or malformed row")
            row = dict(zip(header, (value.strip() for value in line)))
            frame = row["frame"]
            if not frame:
                raise ValueError(f"{path}:{reader.line_num}: empty frame ID")
            if frame in rows:
                raise ValueError(f"{path}:{reader.line_num}: duplicate frame {frame!r}")
            if row[binary_field] not in ("0", "1"):
                raise ValueError(
                    f"{path}:{reader.line_num}: {binary_field} must be 0 or 1"
                )
            row[binary_field] = int(row[binary_field])
            rows[frame] = row
        if not rows:
            raise ValueError(f"{path}: no data rows")
        return rows


def score(cases):
    counts = {"TP": 0, "FP": 0, "FN": 0, "TN": 0}
    errors = []
    for name, label, prediction, notes in cases:
        outcome = (
            ("TP" if prediction else "FN") if label else ("FP" if prediction else "TN")
        )
        counts[outcome] += 1
        if outcome in ("FP", "FN"):
            errors.append((outcome, name, notes))
    print(" ".join(f"{key}={value}" for key, value in counts.items()))
    tp, fp, fn = counts["TP"], counts["FP"], counts["FN"]
    precision = (
        f"{tp / (tp + fp):.3f}" if tp + fp else "undefined (no predicted positives)"
    )
    recall = f"{tp / (tp + fn):.3f}" if tp + fn else "undefined (no labeled positives)"
    print(f"Precision: {precision}\nRecall: {recall}")
    print("Errors:")
    if not errors:
        print("  none")
    for outcome, name, notes in errors:
        print(f"  {outcome}: {name} — {notes}")


def synthetic():
    # Each scenario stipulates the context a human could see beyond the boxes.
    from vra.fouls.reaping import ReapingDetector
    from vra.report.schema import Detection

    # Each box is (label, bbox, track_id). Coordinates are normalized xyxy.
    a = ("leg", [0.0, 0.0, 0.5, 0.5], 0)
    overlap = [0.1, 0.1, 0.6, 0.6]  # IoU ~0.47
    apart = [0.6, 0.6, 0.9, 0.9]
    cases = [
        ("clear overlap", 1, [a, ("leg", overlap, 1)], "clear candidate"),
        ("ambiguous overlap", 1, [a, ("left_leg", overlap, 2)], "uncertain; inspect"),
        ("clear separation", 0, [a, ("leg", apart, 1)], "no candidate"),
        (
            "incidental overlap",
            0,
            [a, ("leg", [0.2, 0.2, 0.7, 0.7], 1)],
            "perspective overlap without contact",
        ),
        (
            "missed contact",
            1,
            [a, ("leg", [0.4, 0.1, 0.9, 0.6], 1)],
            "true contact but overlap below threshold",
        ),
        (
            "mistaken shared ID",
            1,
            [a, ("leg", overlap, 0)],
            "different people share an ID",
        ),
        (
            "missing track IDs",
            1,
            [("leg", a[1], None), ("leg", overlap, None)],
            "IDs unavailable",
        ),
        (
            "mistaken distinct IDs",
            0,
            [a, ("leg", overlap, 3)],
            "same person has two IDs",
        ),
        ("missing leg detection", 1, [a], "second leg not detected"),
    ]
    print(
        "Synthetic illustrations only; labels are stipulated, not real-world ground truth."
    )
    print("This evaluates inspection flags, not foul or model accuracy.")
    results = []
    for name, label, boxes, notes in cases:
        detections = [
            Detection(label=kind, bbox=box, track_id=track_id)
            for kind, box, track_id in boxes
        ]
        prediction = (
            ReapingDetector(overlap_threshold=0.15).trigger(
                detections, frame_index=0, timestamp_s=0.0
            )
            is not None
        )
        results.append((name, label, int(prediction), notes))
    score(results)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("labels", nargs="?", help="CSV: frame,label,notes")
    parser.add_argument("predictions", nargs="?", help="CSV: frame,prediction")
    args = parser.parse_args()
    if (args.labels is None) != (args.predictions is None):
        parser.error("provide both CSV paths, or neither for synthetic examples")
    try:
        if args.labels is None:
            synthetic()
            return
        labels = read_csv(args.labels, ("frame", "label", "notes"), "label")
        predictions = read_csv(args.predictions, ("frame", "prediction"), "prediction")
        missing = labels.keys() - predictions.keys()
        extra = predictions.keys() - labels.keys()
        if missing or extra:
            raise ValueError(
                f"frame mismatch: missing predictions={sorted(missing)!r}; "
                f"extra predictions={sorted(extra)!r}"
            )
        print("Inspection flags only; labels are not foul or model accuracy.")
        score(
            (frame, row["label"], predictions[frame]["prediction"], row["notes"])
            for frame, row in labels.items()
        )
    except (OSError, UnicodeError, csv.Error, ValueError, ImportError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
