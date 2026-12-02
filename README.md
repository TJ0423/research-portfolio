# Jing Tan — Research Portfolio

I am a master’s student in Data Science & Analytics at Georgetown University. My work connects empirical measurement, operational decision-making, and AI systems. This portfolio brings together selected graduate projects, with my contribution stated separately from team results.

## Selected work

| Project | Focus | Evidence available here |
| --- | --- | --- |
| [Colombian import freight costs](projects/import-freight/) | PySpark, fixed-composition benchmarks, 41.4 million eligible records | Original benchmark module, annual aggregate outputs |
| [Bullwhip Breaker](projects/bullwhip-breaker/) | Inventory decisions, base-stock and tabular Q-learning | Saved team experiment comparison, policy ownership |
| [DevAccess](projects/devaccess/) | Bounded planning, claim verification, multi-turn supervision | Development evaluation counts and limitations |
| [Urban change detection](projects/urban-change-detection/) | U-Net, preprocessing, model comparison | Stored team IoU/F1 comparisons |
| [The Price of Stability](projects/price-of-stability/) | Household costs, affordability, financial buffers | Individual project summary |

## Additional graduate work

- [Housing affordability](projects/housing-affordability/): statistical inference and time series.
- [Smoking and mental distress](projects/smoking-mental-distress/): county-level statistical learning and interpretation.
- [Wikipedia biographies](projects/wikipedia-biographies/): pre-model data preparation for team sentiment analysis.
- [Residential energy](projects/residential-energy/): research communication, website organization, and interpretation.
- [Family structure and economic context](projects/family-structure/): data workflow, exploratory analysis, and visual explanation.

## Read and reproduce

Each project page gives scope and responsibility. Numerical artifacts are saved aggregate outputs from the original projects. Run `python3 scripts/check_saved_results.py` to verify the headline freight ratios and experiment totals from those files. This helper was added for the portfolio; it does not retrain models, reproduce raw-data processing, or rerun the original experiments. The original PySpark module is archived separately with its input requirements.

## Attribution and public scope

Course projects are collaborative except where explicitly marked individual. Team outputs are not claimed as sole-authored work. This repository contains selected summaries, one contribution-attributed source module, and aggregate results. It does not contain complete upstream repositories, private datasets, credentials, model weights, application materials, transcripts, or recommendation letters.

No blanket software license is granted for the repository. Public availability does not transfer ownership of collaborators’ work or third-party data. See [provenance](PROVENANCE.md) for artifact origins. Portfolio documentation and the result-checking helper were prepared with AI-assisted editing and checked against saved project evidence.
