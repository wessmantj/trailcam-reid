# trailcam-reid

Trail cam computer-vision project, two stages:

1. **Stage 1 — identifier:** classify trail cam images as empty / buck / doe / other.
2. **Stage 2 — individual buck re-ID:** recognize *which specific buck* a crop is, across
   cameras and days within one season.

Both stages are benchmarked against open models (MegaDetector, BioCLIP, a local VLM,
and no-training embedding baselines) plus a small frontier-model spot check.
Deliverable is models + experiments + a write-up. No frontend.

## Results

_(results table goes here once we have numbers — every number reproducible from a
config + seed)_

## Layout

```
configs/            one YAML per experiment
data/               gitignored — raw/ (personal, private) and processed/
scripts/            download, convert, extract frames, strip GPS
src/trailcam/
  device.py         get_device(): cuda -> mps -> cpu
  data/             datasets & transforms
  models/           classifier / re-ID embedder heads
  train/            training loops
  eval/             metrics
  baselines/        MegaDetector, BioCLIP, VLM, embedding baselines
notebooks/          Colab runs + analysis
results/            tables, plots, spot-check CSVs
tests/
```

See `GLOSSARY.md` for terms, `DATA.md` for sources/licenses/privacy,
`LABELING.md` for labeling rules, `MODEL_CARD.md` for capabilities/limits.

## Setup

System Python on this machine is 3.14, which is too new for PyTorch wheels, so we
use a dedicated **3.12** environment (created with [`uv`](https://docs.astral.sh/uv/)):

```bash
uv venv --python 3.12
source .venv/bin/activate
uv pip install -e ".[dev]"
```

Install the privacy git hook (blocks committing images / anything under data/):

```bash
git config core.hooksPath scripts/git-hooks
```

Quick check the toolchain + device:

```bash
python -c "from trailcam.device import get_device; print(get_device())"
```

## Where my data goes

Drop exported Moultrie photos under `data/raw/`, **keeping the per-camera folder
structure** (that grouping powers our split-by-camera rule). `data/` is gitignored —
raw personal photos never enter git history.
