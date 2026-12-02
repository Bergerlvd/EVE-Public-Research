# Demonstrator 01 — source origins

This standalone Python 3 example uses synthetic records to illustrate why repeated reports derived from one origin should not be counted as independent corroboration. Run `python demonstrators/source_origins.py` from the repository root. Six deterministic checks compare declared origin counts with expected counts. Baseline: counting every report separately. Metric: exact match to the expected count.

Limitations: origin labels are supplied, not independently discovered or authenticated. Distinct labels do not establish actual independence, truth or source quality. This is educational code, not the private EVE engine or a benchmark of its performance. No external dependencies or API calls.
