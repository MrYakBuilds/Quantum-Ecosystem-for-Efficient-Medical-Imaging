"""Read only anonymized split metadata and emit counts. No image/model access."""
import argparse
import csv
import json


def inspect(rows):
    groups = {"train": set(), "test": set(), "validation": set()}
    counts = dict.fromkeys(groups, 0)
    for row in rows:
        group = (row.get("split") or "").strip().lower()
        subject = (row.get("subject_id") or "").strip()
        if group not in groups or not subject:
            raise ValueError("Expected a nonempty subject_id and train, validation or test")
        groups[group].add(subject)
        counts[group] += 1
    if not groups["train"] or not groups["test"]:
        raise ValueError("Both train and test are required")
    shared = set()
    for a, b in (("train", "test"), ("train", "validation"), ("validation", "test")):
        shared.update(groups[a] & groups[b])
    return {"rows": counts, "subjects": {k: len(v) for k, v in groups.items()},
            "shared": len(shared), "next": "resplit" if shared else "review"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("metadata")
    args = parser.parse_args()
    with open(args.metadata, encoding="utf-8-sig", newline="") as source:
        result = inspect(csv.DictReader(source))
    print(json.dumps(result, indent=2))
    raise SystemExit(2 if result["shared"] else 0)
