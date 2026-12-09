# World Bank Credit Network Analysis

Analysis of international credit flows using World Bank data.

The project builds a directed, weighted network of countries from World Bank contract awards and compares a custom centrality metric with traditional network measures.

## Context

The project was originally developed in 2016 at the Federal University of Rio de Janeiro (UFRJ) as a research project for the "Complex Networks" (*Redes Complexas*) course, and was later published here for archival and reproducibility purposes.

## Project Overview

The project uses the World Bank's **Major Contract Awards** dataset. Each contract associates a supplier country with a borrower country and a contract amount. The analysis aggregates these records into country-to-country relationships.

The original study interprets these relationships as credit flows. The graph itself records supplier-to-borrower contract relationships; the supplier's country is used as a proxy for the origin of funding, as discussed in the report.

## Data

The files in [`data/`](data/) contain 145,244 contract records covering fiscal years 2004–2017. The report dates the data extraction to November 6, 2016; fiscal year 2017 begins in 2016.

| File | Contents |
| --- | --- |
| [`Major_Contract_Awards.csv`](data/Major_Contract_Awards.csv) | Six-column input used by `convert.py`, without a header row and with numeric amounts. |
| [`Major_Contract_Awards_complete.csv`](data/Major_Contract_Awards_complete.csv) | Eight-column version with a header, sector and supplier fields, and dollar-prefixed amounts. It cannot be passed directly to the current converter. |

The converter expects columns in this order:

```text
Fiscal Year, Borrower Country, Borrower Country Code, Supplier Country, Supplier Country Code, Amount (USD)
```

This line describes the schema; do not add it as a header to the converter's input.

## Method

1. Creates one vertex per country, identified by its country code.
2. Adds directed edges from **supplier country → borrower country**.
3. Sums contract amounts for each country pair across all fiscal years and expresses edge weights in **millions of USD**. Domestic contracts become self-loops.
4. Applies the custom iterative centrality metric in `main.py`.
5. Computes degree, betweenness, closeness, Katz, and PageRank rankings in `metrics.py`.

The custom metric uses contract weights. The traditional measures are calculated without passing those weights to graph-tool; degree is the sum of incoming and outgoing degrees.

## Results and Reports

The reports describe the methods, assumptions, and final results:

- [English report](reports/report-translated-en/World_Bank_Credit_Network_Analysis_EN.pdf)
- [Original report in Portuguese](reports/report-original-ptbr/Analise_Credito_Banco_Mundial.pdf)

The [`reports/`](reports/) directory also includes LaTeX sources and the original presentation.

![Country network generated from World Bank contract awards](out/g.png)

## Dependencies

This project uses Python 2.7 and graph-tool. To run the original code on Linux x86-64, use an isolated Conda environment with the archived graph-tool 2.29 build for Python 2.7. Current graph-tool releases do not support Python 2.7.

Install [Miniforge](https://github.com/conda-forge/miniforge), then open a new terminal and create the environment:

```bash
conda create -n wb-py27 --override-channels \
  -c conda-forge/label/cf202003 \
  "python=2.7" "graph-tool=2.29=py27*"

conda activate wb-py27
```

Conda installs Python and graph-tool's dependencies inside the environment; a separate system installation of Python 2.7 is not required.

If `conda` is not found after installing Miniforge in its default location, initialize it for Bash:

```bash
source ~/miniforge3/etc/profile.d/conda.sh
conda init bash
```

Verify the environment before running the scripts:

```bash
python --version
python -c "import graph_tool; import graph_tool.all; print(graph_tool.__version__)"
```

The expected versions are Python 2.7.x and graph-tool 2.29.

These commands target the archived Linux x86-64 packages. They are a legacy setup recipe, not a fully locked or automatically tested environment.

## How to Run

Activate the environment and run the following commands from the repository root. The scripts must be executed from `src/` because their data and output paths are relative to the current working directory.

```bash
conda activate wb-py27
mkdir -p out
cd src

# Convert the CSV data into a country-level graph and draw it.
python convert.py

# Calculate and print the custom World Bank centrality ranking.
python main.py

# Calculate and print the traditional centrality rankings.
python metrics.py
```

`convert.py` reads `data/Major_Contract_Awards.csv` and writes `out/wb_data.gml` and `out/g.png`, overwriting existing output files. Both analysis scripts read `out/wb_data.gml` and print their results to the terminal. To use the graph already included in the repository, skip `convert.py`.

### Interpreting the Output

- `main.py` prints one row per country: `rank vertex_index centrality_score`, ordered from highest to lowest score.
- `metrics.py` prints the vertex indices of the ten most and least central countries for each measure, plus the degree array.
- Country names and codes are stored in the graph's `name` and `code` vertex properties. Printed indices are internal graph identifiers, not country codes.

### Dataset-Specific Assumptions

`main.py` removes vertex `220`, which the original code identifies as the Marshall Islands, before calculating the custom ranking. This hard-coded index assumes the original vertex ordering and must be checked when changing the input data. Removing a vertex can change subsequent vertex indices, so do not assume the indices printed by `main.py` match those printed by `metrics.py`, which loads the full graph.

The scripts preserve the original research workflow. Rebuilding the graph or changing the dataset requires reviewing these assumptions before comparing results with the reports.

## License

This project is licensed under the GNU General Public License v2.0. See the `LICENSE` file for details.
