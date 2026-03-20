# public-cursor

Workspace repository for Cursor Cloud Agent API tasks.

This repo is used as a sandbox by [Vibe Track](https://github.com/simontt88/vibe-track-open) to run Cursor Cloud Agents programmatically.

## Doc-front template reuse clustering (baseline)

This repo now includes a minimal, dependency-light baseline that:
- Masks the face region (given a bbox) on doc-front images
- Extracts a deterministic 512-d embedding (placeholder adapter; swap to ONNX in real env)
- Runs DBSCAN clustering on cosine distance

### Install (dev)

```bash
python -m pip install -e ".[dev]"
```

### Run

Input format is intentionally simple for sandbox usage:
- `--images-npy`: a `.npy` file containing an array shaped `(N, H, W, C)`
- `--face-bboxes-json`: JSON mapping index (string or int) to `[x1,y1,x2,y2]`

```bash
docfront-cluster \
  --images-npy data/images.npy \
  --face-bboxes-json data/bboxes.json \
  --out-csv out/labels.csv
```
