# Model Card

_(fill in once models exist)_

## What it does

- Stage 1: classifies trail cam crops as empty / buck / doe / other.
- Stage 2: re-identifies individual bucks within a season (open-set).

## What it can't do / known failure modes

- _(e.g. distant/partial animals, heavy IR blur, bucks after antler shed, unseen individuals)_

## Training data & intended use

- _(public camera-trap data + my own Moultrie photos; research/personal use only)_

## Evaluation

- Split by camera + date (never random). Re-ID is open-set.
- Day vs night IR reported separately; hard-case subsets tagged.
