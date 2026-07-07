# two-tower-recsys

A two-stage recommender: a **two-tower retrieval** model narrows millions of items to a few
hundred candidates, and a **learned ranker** (LightGBM LambdaRank) orders them. Served over
FastAPI, with the emphasis on an **offline-evaluation methodology** that holds up under
scrutiny — time-based splits, a popularity baseline, sampled-vs-full-corpus comparison, and
inverse-propensity-scored counterfactual estimation.

> ⚠️ Work in progress. Scaffolding and design are in place; models, evaluation, and serving
> land phase by phase. See [`docs/`](docs/) for requirements and (soon) design and
> evaluation notes.

## Status

Phase 0 — scaffolding. Requirements are documented; the pipeline is under construction.

## License

MIT
