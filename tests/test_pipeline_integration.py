"""End-to-end repository quality and data pipeline integration tests."""

import csv
import glob
import os
import re
import subprocess
import sys
import tomllib

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def _detect_gen_args(script_path: str, out_dir: str) -> list[str]:
    with open(script_path, encoding="utf-8", errors="replace") as f:
        src = f.read()
    args = [sys.executable, script_path]
    if '"--out"' in src or "'--out'" in src:
        args.extend(["--out", out_dir])
    if '"--records"' in src or "'--records'" in src:
        args.extend(["--records", "100"])
    if '"--journeys"' in src or "'--journeys'" in src:
        args.extend(["--journeys", "100"])
    if '"--shipments"' in src or "'--shipments'" in src:
        args.extend(["--shipments", "100"])
    if '"--patients"' in src or "'--patients'" in src:
        args.extend(["--patients", "40"])
    if '"--encounters"' in src or "'--encounters'" in src:
        args.extend(["--encounters", "80"])
    return args


def test_synthetic_data_pipeline_runs_cleanly(tmp_path):
    script_path = os.path.join(REPO_ROOT, "scripts", "01_generate_synthetic_data.py")
    assert os.path.isfile(script_path), "Missing synthetic data generator script"
    cmd = _detect_gen_args(script_path, str(tmp_path))
    cp = subprocess.run(cmd, cwd=str(tmp_path), capture_output=True, text=True, timeout=60)
    assert cp.returncode == 0, f"Generator failed: {cp.stderr}"

    csv_files = glob.glob(os.path.join(str(tmp_path), "**", "*.csv"), recursive=True)
    assert csv_files, "Generator did not emit any CSV files"
    for csv_file in csv_files:
        with open(csv_file, encoding="utf-8", newline="") as f:
            rows = list(csv.reader(f))
        assert len(rows) >= 2, f"Expected header + rows in {csv_file}"
        assert len(rows[0]) >= 2, f"Expected >=2 columns in {csv_file}"


def test_sql_scripts_are_valid():
    sql_files = sorted(glob.glob(os.path.join(REPO_ROOT, "sql", "*.sql")))
    assert sql_files, "Expected at least one SQL file under sql/"
    for sql_file in sql_files:
        with open(sql_file, encoding="utf-8", errors="replace") as f:
            content = f.read().strip()
        assert len(content) > 40, f"SQL file too short: {sql_file}"
        assert content.count("(") == content.count(")"), f"Unbalanced parens in {sql_file}"
        upper = content.upper()
        assert re.search(r"\b(CREATE|SELECT|WITH)\b", upper), f"No SQL keywords in {sql_file}"


def test_project_packaging_and_dashboard():
    pyproject = os.path.join(REPO_ROOT, "pyproject.toml")
    assert os.path.isfile(pyproject)
    with open(pyproject, "rb") as f:
        parsed = tomllib.load(f)
    assert "project" in parsed and "name" in parsed["project"]

    dashboard = os.path.join(REPO_ROOT, "dashboard.html")
    if os.path.isfile(dashboard):
        with open(dashboard, encoding="utf-8", errors="replace") as f:
            html = f.read()
        assert "<html" in html.lower() and "</html>" in html.lower()
