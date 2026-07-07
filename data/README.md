# Data

Raw and derived data are **not** committed — everything under `data/` except this file
is git-ignored. The pipeline downloads and builds them reproducibly.

## Layout

| Directory          | Contents                                                        |
| ------------------ | --------------------------------------------------------------- |
| `data/raw/`        | Untouched downloads (MovieLens-25M zip, RetailRocket CSVs).     |
| `data/interim/`    | Cleaned, typed, deduplicated event tables.                      |
| `data/processed/`  | Model-ready splits and feature tables (Parquet).                |
| `data/external/`   | Anything fetched from a third party that isn't the main corpus. |

## Sources

- **MovieLens-25M** (primary) — 25M ratings, 62k movies, timestamped.
  <https://grouplens.org/datasets/movielens/25m/>. Non-commercial research license;
  see the dataset's own `README` for citation terms.
- **RetailRocket** (appendix) — real logged e-commerce events (view / addtocart /
  transaction) used to demonstrate inverse-propensity-scored evaluation on genuinely
  logged data. <https://www.kaggle.com/datasets/retailrocket/ecommerce-dataset>.

## Reproducing

```bash
python -m twotower.data.download --dataset movielens-25m
```

(The download/prepare CLI lands in the data phase.)
