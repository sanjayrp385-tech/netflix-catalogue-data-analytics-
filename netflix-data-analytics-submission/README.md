# Netflix Catalogue Analysis

This repository contains the dashboard and supporting files for my Data Analytics assignment on the Netflix catalogue and K-Means clustering.

## What is included

- `dashboard/index.html` — the interactive dashboard. Open it in a browser; no installation is needed.
- `data/netflix_demo_500.csv` — a 500-row demonstration file used to test the dashboard's search and filtering.
- `notebooks/kmeans_analysis_demo_data.ipynb` — a reproducible K-Means workflow (preprocessing, k=3 clustering, cluster summaries, silhouette score, and chart) run on the included demonstration CSV.
- `src/inspect_data.py` — a small Python script to load the CSV and print basic checks.
- `SOURCES.md` — dataset background and source information.

## Important note about the data

The CSV in this repository is **demonstration data, not the original Netflix dataset**. It contains 30 sample entries and 470 generated demo records. It is included to demonstrate the dashboard controls and should not be used as evidence about Netflix's actual catalogue.

The dashboard separately displays the 8,807-title totals and K-Means cluster counts reported in the project presentation. Those figures were not recalculated from the demonstration CSV. The presentation reports three clusters: 2,657 TV Shows, 5,532 Movies, and a mixed cluster of 618 titles (599 Movies and 19 TV Shows).

## Run the dashboard

1. Download or clone this repository.
2. Open `dashboard/index.html` in a web browser.
3. Use the search box and filters to explore the demonstration rows.

## Run the K-Means notebook

Use Python 3 with Jupyter installed. From the repository root, install the packages and launch Jupyter:

```bash
pip install -r requirements.txt
jupyter notebook
```

Open `notebooks/kmeans_analysis_demo_data.ipynb` and run all cells. The notebook's calculated clusters and silhouette score are for the 500-row demonstration CSV only; they do not reproduce the presentation's 8,807-row results.

## Check the CSV with Python

Install pandas if needed, then run:

```bash
python src/inspect_data.py
```

The script prints the row/column count and a preview.

## Limitations

The reported catalogue snapshot is dated through September 2021. Catalogue counts describe listed content, not viewing popularity or audience demand. The reported silhouette score (0.5196) is a cluster-separation measure, not model accuracy.
