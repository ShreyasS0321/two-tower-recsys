# Requirements

This is the *what*. It fixes the scope, the deliverables, and the bar the project has to
clear. The *how* lives in `DESIGN.md`; the evaluation methodology lives in `EVALUATION.md`.

## Overview

Build a two-stage recommender — two-tower retrieval feeding a learned ranker, served over an
API — and evaluate it with a methodology that holds up under scrutiny: strict time-based
splits, a popularity baseline on every metric, sampled-vs-full-corpus comparison, and
inverse-propensity-scored counterfactual estimation. The evaluation is the part the project
takes most seriously.

## Scope

### In scope
- A **two-tower retrieval** model (user tower, item tower) trained with in-batch negatives,
  temperature-scaled softmax, and a sampling-bias (logQ) correction.
- A **session/sequence tower** on the query side, evaluated as a capacity-controlled
  ablation (does the extra structure beat a parameter-matched baseline?).
- An **approximate nearest-neighbor** index (FAISS) for retrieval, benchmarked against
  exact brute-force search.
- A second-stage **ranker** (LightGBM LambdaRank) over the retrieved candidates.
- An **offline-evaluation harness**: time-based splits, a popularity baseline,
  sampled-vs-full-corpus metric comparison, and inverse-propensity-scored counterfactual
  estimation.
- A **FastAPI** service wrapping retrieval + ranking, with reported p99 latency and
  documented cold-start behavior.

### Out of scope
- Online serving at real scale, a real feature store, or streaming/real-time index updates.
  These are acknowledged in the design where relevant but not built.
- Distributed / multi-GPU training. Everything runs on a single machine.
- A production frontend or a live A/B test. Evaluation is offline; the goal is to make the
  offline numbers trustworthy, not to run an experiment platform.

## Data requirements

- **Primary: MovieLens-25M.** ~25M timestamped ratings over ~62k movies. The timestamp is
  mandatory — it is what makes time-based splitting possible. A rating (optionally above a
  threshold) is treated as a positive interaction.
- **Appendix: RetailRocket.** Real logged e-commerce events (view / addtocart /
  transaction). Used specifically to demonstrate propensity-scored evaluation on genuinely
  logged data, where MovieLens can only offer simulated propensities.
- All data is downloaded and prepared reproducibly; nothing is committed (see
  `data/README.md`).

## Functional requirements

1. **Reproducible data pipeline.** A command downloads, cleans, types, and deduplicates the
   interaction log and writes deterministic time-based train/validation/test splits.
2. **Retrieval.** Given a user, produce a ranked candidate set from the full item corpus via
   the two-tower model + ANN index.
3. **Ranking.** Given a user and a candidate set, produce a final ordered top-K using a
   feature-rich ranker.
4. **Evaluation.** Compute Recall@K, NDCG@K, MAP, and coverage/novelty on the temporal
   holdout; produce the popularity baseline, the sampled-vs-full-corpus comparison, and
   IPS/SNIPS counterfactual estimates.
5. **Serving.** Expose `GET /recommend?user_id=…` returning top-K, with a documented
   cold-start path for unseen users and items.

## Non-functional requirements

- **Honest reporting.** Every model metric is reported next to the popularity baseline and
  on strict time-based splits. Where a shortcut (e.g. sampled metrics, simulated
  propensities) is used, it is stated plainly.
- **Reproducibility.** Fixed seeds; a documented one-command path from raw data to reported
  results.
- **Latency awareness.** Retrieval and the served endpoint report p99, not just mean.
- **Code quality.** Typed library code, ruff + mypy clean, tests green in CI from the first
  commit.

## Deliverables

- The `twotower` library (data, retrieval, ranking, eval, serving modules).
- Notebooks: EDA, retrieval + ablation, ranking, and the evaluation notebook (plus the
  RetailRocket IPS appendix).
- A results table and figures in the README — including the sampled-vs-full-corpus figure.
- A running FastAPI service with a latency table and cold-start notes.

## Success criteria

The project is complete when a reader can, from the repo alone:

1. Reproduce the reported metrics with one documented command.
2. See the two-tower model beat the popularity baseline on a time-based split.
3. See the sampled offline metric disagree with the full-corpus result.
4. Read an IPS/SNIPS counterfactual estimate with its variance-reduction caveat stated.
5. Call the served endpoint and see a p99 latency number and a documented cold-start answer.
