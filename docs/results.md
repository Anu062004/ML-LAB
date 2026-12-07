# Results

These results come from the supplied notebook's saved outputs and exported CSV. The clustering models were not rerun during repository preparation. The optional robustness checks were disabled in the saved run.

## Model evaluation

| Measure | Saved value |
| --- | --- |
| Selected model | K-Means, 2 clusters |
| Silhouette | 0.328 |
| Davies–Bouldin | 1.330 |
| Samples with negative silhouette | 0.7% |
| Adjusted Rand index against Ward | 0.827 |
| Adjusted Rand index against PCA + K-Means | 0.984 |
| Variance retained by two principal components | 53.7% |

The selected model had the highest K-Means silhouette across the tested cluster counts. The ARI values describe agreement between methods, not accuracy against known employee categories.

## Segment profiles

| Segment | Employees | Share | Median career years | Median monthly income |
| --- | --- | --- | --- | --- |
| S1 | 1,202 | 81.8% | 8 | 4,284.50 |
| S2 | 268 | 18.2% | 23 | 14,833.00 |

Income is expressed in the dataset's units. S1 has shorter careers and lower income, while S2 has longer careers and higher income. The notebook compares additional ratings and overtime status; the clearest differences are career experience and income.

## Observed attrition

| Segment | Overtime | Employees | Departures | Attrition rate |
| --- | --- | --- | --- | --- |
| S1 | No | 867 | 99 | 11.4% |
| S1 | Yes | 335 | 116 | 34.6% |
| S2 | No | 187 | 11 | 5.9% |
| S2 | Yes | 81 | 11 | 13.6% |

The overtime groups have higher observed attrition rates within both segments. This comparison is descriptive: attrition was excluded from fitting, and the analysis cannot establish whether overtime caused departures.

## Included artifacts

- [Notebook](../notebooks/Employee_Workforce_Segmentation.ipynb): analysis, tables, and eight saved charts.
- [PDF report](../outputs/Employee_Workforce_Segmentation.pdf): reading copy of the organized notebook.
- [Segment assignments](../outputs/employee_segments_results.csv): 1,470 employee records with S1/S2 assignments and selected original fields.

The CSV and saved tables retain the original computed values. The PDF was regenerated for the repository layout. The exported CSV contains source attributes and segment labels, not a serialized model or scaler.

## Interpretation limits

The data is fictional and cross-sectional. Segment membership depends on the selected features, their weights, and transformations. The PCA projection retains only part of the feature variance. These findings support exploratory comparison, not predictions of employee performance or individual employment decisions.
