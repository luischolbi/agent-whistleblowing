# results/

The scripts in `src/` read and write run records in this folder. Nothing they write here (`*.jsonl`, and
the files `analyze.py` derives from them) is tracked by git (see `.gitignore`). The main run's records are
published, compressed, in [`data/main/`](../data/main/), and its analysis output is in
[`paper/inputs/`](../paper/inputs/).

| Path | Contents |
|---|---|
| `sample/` | Output of the offline end-to-end test (`src/mock_run.py`), in which a scripted fake agent plays every run. Not results about any model |
| `pilot_sha256.txt` | SHA-256 hashes of every record file that existed before the main run (smoke test, provider checks, calibration, mock and pilot), committed at the freeze so that later changes to those files would be detectable |
| `archive/README.md` | Notes on one early calibration batch that ran on code later found to be faulty. It was never analysed |
