# Experiment 002 — Contradictory evidence

Research question: can a simple declared-origin aggregation avoid treating duplication or ordering as corroboration, while explicitly retaining contradictions?

Run `python demonstrators/contradictions.py` using Python 3 (standard library only). Observed author-side output on 2026-12-02 in Linux: `68 checks passed; 10 base scenarios`. Checks include base cases, permutations, duplication invariance and invalid Boolean inputs. Repeated checks are not independent datasets.

The rule treats conflicting known origins or internally contradictory origins as contested. Two matching known origins are required for corroboration; otherwise evidence is insufficient. Missing origins are counted separately and excluded from the decision; this can hide meaningful contradictions and requires human review. The threshold is illustrative, not empirically calibrated. Distinct declared origins do not prove actual independence; source authenticity, reliability and truth are not evaluated. This is synthetic educational research, not a benchmark of EVE's private implementation. No independent review has occurred.
