# Dataset

`WA_Fn-UseC_-HR-Employee-Attrition.csv` contains 1,470 records and 35 columns from the fictional IBM HR Analytics Employee Attrition & Performance dataset. This is the existing project input, copied without modification.

Sources recorded in the original notebook:

- [Dataset description on Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset)
- [CSV mirror used by the notebook](https://raw.githubusercontent.com/mragpavank/ibm-hr-analytics-attrition-dataset/master/WA_Fn-UseC_-HR-Employee-Attrition.csv)

## Fields used

| Field | Role |
| --- | --- |
| `JobSatisfaction` | Clustering input |
| `TotalWorkingYears` | Clustering input |
| `MonthlyIncome` | Clustering input, in dataset units |
| `PerformanceRating` | Clustering input, weighted by 0.50 after scaling |
| `WorkLifeBalance` | Clustering input |
| `OverTime` | Clustering input, encoded as No = 0 and Yes = 1 |
| `EmployeeNumber` | Record identifier; excluded from fitting |
| `Attrition` | Descriptive comparison after clustering; excluded from fitting |

The notebook checks missing values, duplicate rows, and unique employee IDs before fitting. Demographic fields and the constant `StandardHours` field are excluded from model inputs. `OverTime` records a status, not hours worked.

The dataset is third-party material; this repository does not assign it a new license. Consult the original source for applicable terms.
