# Employee Workforce Segmentation

An exploratory machine-learning project that groups 1,470 fictional employee records using K-Means, Ward hierarchical clustering, and PCA + K-Means.

The selected model uses six features and two clusters. Career experience and monthly income distinguish the resulting segments. Attrition is examined after clustering and is excluded from model fitting.

## Project structure

```text
notebooks/  Analysis code, concise explanations, and saved charts
data/       Input dataset and source documentation
docs/       Setup instructions, methodology, and results explanation
outputs/    Exported segment assignments and PDF report
scripts/    Saved-artifact consistency check
```

## Start here

- [Analysis notebook](notebooks/Employee_Workforce_Segmentation.ipynb)
- [Setup and execution](docs/setup.md)
- [Methodology and model explanation](docs/methodology.md)
- [Results and limitations](docs/results.md)
- [PDF report](outputs/Employee_Workforce_Segmentation.pdf)
- [Dataset details](data/README.md)

## Run locally

From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyterlab
```

Open the analysis notebook and run the cells in order. See the [setup guide](docs/setup.md) for Windows activation, optional robustness checks, and PDF export.

## Saved results

| Measure | Value |
| --- | --- |
| Selected model | K-Means, 2 clusters |
| Silhouette | 0.328 |
| Davies–Bouldin | 1.330 |
| S1: shorter career / lower income | 1,202 employees (81.8%) |
| S2: longer career / higher income | 268 employees (18.2%) |

These are the existing notebook's saved results. Reorganizing the project did not rerun the models. Optional robustness checks remain disabled.

## Check saved artifacts

```bash
python3 scripts/check_project.py
```

This checks code syntax and consistency between the input CSV and exported records. It does not validate model fitting.

## Scope

The data is fictional. Segments are descriptive and do not measure employee value or predict performance. Observed attrition patterns do not establish causation. See [methodology](docs/methodology.md) for assumptions and limitations and [dataset details](data/README.md) for sources.
