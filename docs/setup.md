# Setup and execution

## Environment

Use Python 3.10 or newer and create a virtual environment from the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyterlab
```

On Windows, activate with `.venv\Scripts\activate` instead.

Open `notebooks/Employee_Workforce_Segmentation.ipynb` and select **Run → Run All Cells**. Keep the kernel working directory at either the repository root or `notebooks/`; the notebook resolves its data and output paths from either location.

The CSV is included under `data/`. If it is missing, the notebook attempts to download the original CSV mirror. The analysis otherwise uses local data.

Dependencies are listed without exact pins. The source notebook records Python 3.14.7, pandas 3.1.2, scikit-learn 1.9.1, and SciPy 1.18.1 in its saved output. Those are recorded values, not a newly reproduced or verified environment; library differences may affect results.

## Outputs

- Tables and charts appear in the notebook.
- Running the export cell writes `outputs/employee_segments_results.csv`.
- `outputs/Employee_Workforce_Segmentation.pdf` is a saved reading copy. Running the notebook does not automatically regenerate the PDF.

To create a fresh PDF after rerunning, use JupyterLab's HTML export and print that HTML to PDF from a browser.

## Optional checks

Set `RUN_EXTENDED_CHECKS = True` in section 14 and rerun that cell after the earlier sections. These stability and feature-sensitivity checks take additional time and are disabled in the saved notebook.

For a fast check of notebook syntax and input/export consistency, run:

```bash
python3 scripts/check_project.py
```

This standard-library check does not install dependencies or retrain models.

## Troubleshooting

- **Missing package:** install `requirements.txt` in the environment used by the notebook kernel.
- **Missing CSV:** restore the file under `data/` or allow its download, then rerun from the beginning.
- **Working-directory error:** launch JupyterLab from the repository root and open the notebook under `notebooks/`.
- **Different cluster results:** inspect package versions, the input file, and the metrics before interpreting segment labels.
