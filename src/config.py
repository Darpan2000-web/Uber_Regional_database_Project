from pathlib import Path

# ==========================================================
# Current File Path (src folder)
# ==========================================================

current_file_path = Path(__file__).resolve().parent

# ==========================================================
# Project Root Path
# ==========================================================

project_path = current_file_path.parent

# ==========================================================
# Data Path
# ==========================================================

data_path = project_path / "data"

# ==========================================================
# Clean Data Path
# ==========================================================

clean_data_path = data_path / "clean_data"

# ==========================================================
# Report Path
# ==========================================================

report_path = project_path / "reports"

eda_report_path = report_path / "eda_report"

figure_path = report_path / "figures"

# ==========================================================
# Output Files
# ==========================================================

cleaned_data = clean_data_path / "cleaned_data.csv"

# ==========================================================
# Create Directories
# ==========================================================

for path in [
    clean_data_path,
    report_path,
    eda_report_path,
    figure_path,
]:
    path.mkdir(parents=True, exist_ok=True)