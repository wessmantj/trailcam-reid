# Data

## Sources

| Source | Use | Individual IDs? | License | Status |
|---|---|---|---|---|
| ENA24 (LILA BC) | Stage 1 train/eval | no | _check & record_ | not yet pulled |
| Roboflow Universe trail cam sets | Stage 1 train/eval | no | _per-set, check each_ | not yet pulled |
| My Moultrie photos (2 seasons) | Stage 1 real-world test, Stage 2 (required) | yes (we label) | private | collecting |

Public data has **no individual buck IDs**, so my own data is **required** for Stage 2,
not optional.

## My data

- 2 seasons of footage, mostly photos, from the Moultrie Mobile app (Moultrie cameras).
- Acquisition: actual files (not the API). Bulk download from the Moultrie Mobile web
  portal for Stage 1. Full-res SD-card originals deferred to January (cameras deployed
  in field) — cloud images are cellular-compressed, and re-ID needs fine antler detail.
- Preserve per-camera folder structure on export. Don't rename files (timestamps = dates).

## Privacy (non-negotiable)

- [ ] Strip all GPS/EXIF **before** any image leaves my machine, hits a notebook output,
      or goes to an external model.
- [ ] Get each friend's OK before using their photos.
- [ ] Exclude or blur frames containing people.
- [ ] Raw personal photos never committed (gitignored under `data/raw/`).

## Counts

_(fill in once tallied: total usable photos, and number of individual bucks that recur
5+ times — the latter gates whether Stage 2 is a real experiment or an honest negative
result.)_
