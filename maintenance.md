
# Maintenance Plan: Netflix EDA

| Type | Example | Risk | How to verify |
|---|---|---|---|
| Corrective | Fix missing `country` values breaking a chart | May change other counts | Test on a small DataFrame |
| Adaptive | Update code for a new pandas version | Old functions may be removed | Run notebook and tests |
| Perfective | Add a "top genres" chart | More code to maintain | Compare with a manual count |
| Preventive | Move cleaning code into functions and add tests | Refactor could change results | Tests pass before and after |
