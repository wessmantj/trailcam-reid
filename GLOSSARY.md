# Glossary

Plain-language definitions of terms used in this project. Each term is defined
the first time it comes up in our work; new terms get added here as we go.
Goal: be able to explain every one of these in an interview.

## Models & tasks

- **Classifier** — a model that takes one image and outputs *which category* it
  is (e.g. buck / doe / empty / other), with a confidence per category. Answers
  *what*, not *where*.
- **Detector** — a model that finds *where* objects are: draws a box around each
  one and says "animal here." Answers *where*, not *what*. MegaDetector is a
  detector built for camera-trap photos.
- **MegaDetector** — a free, open, standard detector for camera-trap imagery.
  We use it to localize animals so our classifier only has to do the *what*.
- **Crop** — the rectangle a detector's box cuts out of the full photo. "Classifier
  on detector crops" = MegaDetector cuts out the animal, the classifier only looks
  at that cutout (background removed = easier problem).
- **Detection plumbing** — informal term for the fiddly internals of training a
  detector from scratch: proposing candidate boxes, matching boxes to objects,
  merging overlapping boxes (NMS), scoring box accuracy during training. We avoid
  this by using MegaDetector off the shelf.
- **Embedding** — a model's way of turning an image into a list of numbers (a
  "fingerprint") so that *similar* images get *similar* numbers. For re-ID, two
  photos of the same buck should produce near-identical fingerprints.
- **Embedding baseline** — the no-training re-ID baseline: take an off-the-shelf
  model (DINOv2 / CLIP / BioCLIP), get fingerprints, compare with cosine similarity.
  Our trained re-ID model must beat this or the write-up says it didn't.

## Evaluation

- **Labeling budget** — the finite time/effort spent hand-labeling. Drawing boxes
  is expensive; labeling a pre-made crop is cheap. Design choices "spend" this budget.
- **Empty-frame filtering (rate)** — trail cams fire on wind/branches/heat, so many
  frames have no animal. The filtering rate = how well empties are thrown out
  automatically. MegaDetector finding nothing = frame filtered as empty.
- **Confusion matrix** — a grid showing not just how often the model is wrong but
  *how*: e.g. "doe predicted as buck 40 times."
- **Precision (per-class)** — when the model says "buck," how often is it right?
- **Recall (per-class)** — of all the real bucks, how many did the model catch?
  (You can have high precision but miss half the bucks = low recall. Report both.)
- **Open-set** (re-ID) — the test set contains individuals *never seen in training*.
  The model must handle strangers; "I've never seen this one" is a valid correct
  answer. Harder and more honest than closed-set.
- **Split by camera + date** — we never split train/test randomly. Trail cams fire
  in bursts of near-duplicate frames, which would leak across a random split and
  inflate scores. We split so whole cameras/dates stay on one side.

<!-- Add new terms as they come up: triplet loss, ArcFace, hard-example mining,
     mAP, rank-1 / rank-5, verification ROC, scheduler, early stopping, etc. -->
