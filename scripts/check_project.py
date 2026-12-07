"""Check notebook syntax and agreement between bundled input and exported rows."""

import ast
import csv
import json
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    notebook = json.loads(
        (root / "notebooks/Employee_Workforce_Segmentation.ipynb").read_text()
    )
    assert notebook["nbformat"] == 4
    code_cells = [c for c in notebook["cells"] if c["cell_type"] == "code"]
    assert code_cells, "Notebook contains no code"
    for index, cell in enumerate(code_cells):
        ast.parse("".join(cell["source"]), filename=f"code_cell_{index}")
        assert not any(o.get("output_type") == "error" for o in cell.get("outputs", []))

    with (root / "data/WA_Fn-UseC_-HR-Employee-Attrition.csv").open(
        newline="", encoding="utf-8-sig"
    ) as handle:
        raw = list(csv.DictReader(handle))
    with (root / "outputs/employee_segments_results.csv").open(newline="") as handle:
        results = list(csv.DictReader(handle))

    assert len(raw) == len(results) == 1470, "Unexpected record count"
    source_by_id = {row["EmployeeNumber"]: row for row in raw}
    assert len(source_by_id) == len(raw), "Duplicate source identifiers"
    assert len({row["EmployeeNumber"] for row in results}) == len(results)
    assert {row["EmployeeNumber"] for row in results} == set(source_by_id)
    assert {row["Segment"] for row in results} == {"S1", "S2"}
    for row in results:
        source = source_by_id[row["EmployeeNumber"]]
        for field, value in row.items():
            if field != "Segment":
                assert value == source[field], f"Changed {field} for employee {row['EmployeeNumber']}"

    print(f"Passed: {len(code_cells)} code cells parse; 1,470 exported records match the input.")
    print("This checks saved artifacts; it does not rerun or validate the fitted models.")


if __name__ == "__main__":
    main()
