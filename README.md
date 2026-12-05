# Film and TV trends across countries (Netflix Top 10)

JEM207 Data Processing in Python, Charles University. Team: _add names_.

Short description of the research question goes here. The full project
description is in `reports/` as a PDF, as the assignment requires.

## Repository structure

```
.
├── data/
│   ├── raw/          # downloaded files, never edited by hand (not in git)
│   └── processed/    # cleaned / merged tables made by our code (not in git)
├── notebooks/        # Jupyter notebooks for exploration and the final story
├── reports/
│   └── figures/      # exported charts
├── src/              # reusable Python code (download, cleaning, analysis)
│   ├── config.py     # paths and URLs in one place
│   └── download.py   # downloads the Netflix Top 10 files
├── requirements.txt
└── README.md
```

## Setup (run once)

Needs Python 3.11 or newer and git.

```bash
git clone <repo-url>
cd <repo-folder>

python -m venv .venv
# Windows (PowerShell):  .venv\Scripts\Activate.ps1
# macOS / Linux:         source .venv/bin/activate

pip install -r requirements.txt
```

In VS Code, pick the `.venv` interpreter (Ctrl+Shift+P, "Python: Select
Interpreter") so notebooks use the same packages.

## Get the data

```bash
python -m src.download            # downloads what is missing into data/raw/
python -m src.download --refresh  # downloads the latest weekly files again
```

Data source: [Netflix Top 10](https://www.netflix.com/tudum/top10), weekly
since June 2021, free and without login.

## Run the analysis

Open the notebooks in `notebooks/` and run them in order (01, 02, ...).
