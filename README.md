# Employee Workforce Segmentation

Which employee profiles emerge when we group people by their work experience, pay, and workplace ratings? This machine learning lab explores that question using 1,470 fictional employee records from the IBM HR Analytics dataset. The clearest differences between the two groups are total working years and monthly income.

[Open the analysis notebook](notebooks/Employee_Workforce_Segmentation.ipynb) · [Read the PDF report](outputs/Employee_Workforce_Segmentation.pdf) · [View the segment assignments](outputs/employee_segments_results.csv)

## What the model found

The notebook compares K-Means, Ward hierarchical clustering, and K-Means on two principal components for 2 through 8 clusters. Among the K-Means models fitted on all six features, two clusters had the highest silhouette score (0.328). The table summarizes that model's saved assignments. Income is reported in the dataset's units.

| Segment | Employees | Share | Median years worked | Median monthly income |
| --- | ---: | ---: | ---: | ---: |
| S1 · Shorter careers, lower income | 1,202 | 81.8% | 8 | 4,284.50 |
| S2 · Longer careers, higher income | 268 | 18.2% | 23 | 14,833.00 |

The six inputs are job satisfaction, total working years, monthly income, performance rating, work–life balance, and overtime status. Attrition enters the analysis only after the model assigns segments. In S1, 34.6% of employees with recorded overtime left, compared with 11.4% of those without it. This comparison describes an association in fictional data. [Methodology](docs/methodology.md) · [Results and limitations](docs/results.md)

## Run the notebook

Use Python 3.10 or newer. The repository includes the input CSV.

```bash
git clone https://github.com/Anu062004/ML-LAB.git
cd ML-LAB
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyterlab notebooks/Employee_Workforce_Segmentation.ipynb
```

On Windows PowerShell, create the environment with `py -m venv .venv` and activate it with `.\.venv\Scripts\Activate.ps1`. In JupyterLab, choose **Run → Run All Cells**. The final export cell writes the segment assignments to `outputs/employee_segments_results.csv`. [Setup and PDF export instructions](docs/setup.md)

## Faculty walkthrough

1. **Compare the models.** In sections 5–7, show how the silhouette score changes with the number of clusters and why the notebook selects two.
2. **Interpret the split.** Use the PCA scatter plot in section 8 to show the groups, then the profile charts in section 11 to explain what separates them. The scatter plot projects the six model inputs into two dimensions.
3. **Assign a new example.** In section 13, change the monthly income or working years of a hypothetical employee and rerun that cell. The fitted scaler and K-Means model assign the example to S1 or S2. Section 14 contains optional stability checks.

## Repository guide

| Location | Contents |
| --- | --- |
| [notebooks/](notebooks/) | Runnable analysis with saved tables and charts |
| [data/](data/) | Input CSV, source attribution, and field definitions |
| [outputs/](outputs/) | PDF report and one segment assignment per employee |
| [docs/](docs/) | Setup, clustering methodology, and detailed results |
| [scripts/](scripts/) | Consistency check for the saved notebook and CSVs |

To check a fresh checkout, run the following command from the repository root. It uses the Python standard library to check notebook code syntax and match all 1,470 exported records to their source rows.

```bash
python3 scripts/check_project.py
```
