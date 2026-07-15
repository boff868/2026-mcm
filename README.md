# 2026 MCM/ICM Workspace

A working repository for 2026 MCM/ICM mathematical-modeling preparation and analysis. The repository contains contest problem statements, reference papers, report drafts, HTML notes, Python analysis scripts, CSV data, and generated figures.

## Contents

```text
2026_MCM-ICM_Problems/       # Official problem PDFs, data, policy, and summary TeX
Que1.py                      # CPU information collection script
sungrove_optimization_results.csv
reproduced_heatmap.png
sres_analysis_output.png
sungrove_marginal_utility.png
*.docx                       # Draft documents and report materials
*.pdf                        # Reference papers and translated references
*.html                       # Notes or exported pages
```

## Python Requirements

`Que1.py` uses:

```bash
pip install py-cpuinfo psutil
```

Other analysis scripts or notebooks may require additional scientific Python packages depending on the specific experiment.

## How to Run

Run the CPU information script:

```bash
python Que1.py
```

Open the report drafts and PDFs with a document/PDF viewer. The CSV and generated figures are modeling outputs that can be used in reports or further analysis.

## Notes

This repository is a research and competition workspace rather than a single application. Large contest files, papers, drafts, and generated figures are kept together so the modeling workflow can be reviewed later.
