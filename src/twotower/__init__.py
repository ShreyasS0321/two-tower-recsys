"""Two-tower retrieval and learned ranking with an honest offline-eval methodology.

The package is organised around the two stages of a modern recommender and the
evaluation harness that keeps both honest:

- ``twotower.data``   — dataset loading, cleaning, and *time-based* train/val/test splits.
- ``twotower.retrieval`` — the two-tower model and ANN index (pluggable backends).
- ``twotower.ranking`` — the second-stage ranker over retrieved candidates.
- ``twotower.eval``   — metrics, popularity-bias diagnostics, sampled-vs-full-corpus
  comparison, and inverse-propensity-scored counterfactual estimators.
- ``twotower.serving`` — the FastAPI service wrapping retrieval + ranking.

Modules land incrementally, one stage at a time.
"""

__version__ = "0.1.0"
