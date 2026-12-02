# Methodology

## Objective

Group employees with similar attributes and compare the resulting profiles. The analysis is exploratory and unsupervised: it has no target variable or ground-truth segment labels.

## 1. Validate and explore the data

Check the expected 1,470 rows and 35 columns, missing values, duplicates, and unique employee identifiers. Summarize the selected numerical fields and inspect the income distribution. The notebook also checks the recorded overtime and attrition counts.

## 2. Prepare six features

Use job satisfaction, total working years, monthly income, performance rating, work–life balance, and overtime. Encode overtime as 0 or 1, standardize every input with `StandardScaler`, and multiply standardized performance ratings by 0.50.

Scaling keeps features with larger numerical ranges from dominating Euclidean distances. The rating weight is a modeling choice inherited from the analysis, not an estimated parameter. The optional robustness checks examine alternative treatments.

## 3. Compare three methods

| Method | Fitting space | Purpose |
| --- | --- | --- |
| K-Means | Six standardized, weighted features | Main segmentation model |
| Ward hierarchical clustering | Same six features | Hierarchical comparison |
| PCA + K-Means | Two principal components | Reduced-dimensional comparison |

Evaluate cluster counts from 2 through 8. K-Means uses `k-means++` initialization, 30 initializations, random seed 42, and the Lloyd algorithm. PCA uses the full SVD solver.

Evaluate all three sets of labels in the same original, weighted six-feature space:

- **Silhouette:** higher values indicate better separation relative to within-cluster distances.
- **Davies–Bouldin:** lower values indicate better separation relative to cluster spread.
- **Inertia:** inspect the K-Means elbow as a supporting diagnostic; inertia decreases as clusters are added.

## 4. Evaluate the selected model

The notebook explicitly selects K-Means with two clusters. This matches the highest K-Means silhouette score in its saved results. It reports negative silhouette samples and compares labels with Ward and PCA + K-Means using the adjusted Rand index (ARI).

The selection is fixed by `SELECTED_K = 2`; the notebook reports a notice if the best silhouette cluster count differs after a rerun. Downstream segment names and plots assume two clusters.

PCA plots project the full-feature model into two dimensions. They are visual summaries; the selected K-Means model is fitted on six features. The Ward dendrogram displays 18 terminal branches for readability.

## 5. Interpret segments

Order clusters by median monthly income to produce stable descriptive names:

- **S1:** shorter career / lower income.
- **S2:** longer career / higher income.

Compare sizes, career experience, income, ratings, and overtime. Compare observed attrition by segment and overtime only after fitting. These associations do not establish causation, and segment names do not rank employee value or performance.

## 6. Assign new records

Encode new records with the same feature order, reuse the fitted scaler, apply the same rating weight, and predict using the existing K-Means model. Map numeric labels to S1 or S2. Do not fit a new scaler on the new records.

## 7. Optional robustness checks

Set `RUN_EXTENDED_CHECKS = True` to compare labels across:

- 10 random seeds.
- 20 model refits on 80% samples, with preprocessing refitted within each sample.
- Full performance-rating weight, omitted performance rating, and log-transformed income.

The saved notebook has these checks disabled. It does not contain newly verified robustness results.

## Limitations

The dataset is fictional and cross-sectional. Income and career experience are correlated, overtime is only a Yes/No status, and membership can depend on feature transformations. Internal clustering metrics do not establish predictive accuracy or suitability for employment decisions. The workflow does not use a supervised train/test evaluation.
