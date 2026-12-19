# Split Review · imaging archive

**December 2026 · v1.0 of the metadata checker** · [Interactive tutorial](https://mryakbuilds.github.io/fieldnotes-ai/learn/#mri) · [LangGraph review workflow](https://github.com/MrYakBuilds/fieldnotes-ai/blob/main/labs/review.py)

I revisited an older image-classification repository with one question. Could an evaluation reward recognizing a subject instead of learning a class?

The original files remain as archived. Their history predates this repository. The new contribution is an offline check for subjects shared across partitions. It does not run the archived app, load serialized models or evaluate clinical performance.

```sh
python -m unittest -v test_review_split
python review_split.py example.csv
```

The synthetic fixture deliberately puts one subject in two partitions. Expect `shared = 1`, `resplit` and exit code 2. Change the test row from a to e and repeat. The result moves to `review` with exit code 0. Malformed rows fail closed.

Supply only pseudonymous subject IDs and partition names in a local CSV. Keep real records outside this repository. IDs must be stable across visits. Output contains counts only. A zero overlap does not rule out duplicate scans under different IDs or leakage during preprocessing.

The companion workflow consumes the aggregate `shared` field. A positive count takes priority over all other rules. A zero count alone still requires review.
