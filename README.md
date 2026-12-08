# World Bank Credit Network Analysis

Analysis of international credit flows using World Bank data.

The project models credit relationships between financial institutions and funded projects as a directed weighted graph, where edges represent credit transactions. Each institution and project is mapped to its respective country, transforming the data into a network of credit flows between countries. A custom centrality metric is then applied to estimate the relative importance of each country in the network.

## Context

The project was originally developed in 2016 at the Federal University of Rio de Janeiro (UFRJ) as a research project for the "Complex Networks" (*Redes Complexas*) course, and was later published here for archival and reproducibility purposes.

## Project Overview

The project uses the World Bank's **Major Contract Awards** dataset, which contains contracts reviewed and published by the World Bank between projects from different sectors, including infrastructure, agriculture, trade, education, and healthcare, and their corresponding creditor institutions.

The original dataset can be represented as a bipartite graph connecting funded projects to creditor institutions. In this analysis, both sides of the graph are mapped to their respective countries, allowing the data to be transformed into a country-to-country credit network.

## Data

The analysis uses the World Bank **Major Contract Awards** dataset, containing records from 2004 to 2017.

The original dataset used for this project is included in the `data/` directory.

## Method

The project:

- Aggregates credit transactions between countries
- Builds a directed weighted network
- Computes graph properties
- Applies a custom iterative centrality metric
- Ranks countries according to their position in the credit network

## Results and Reports

The documents in the `reports/` directory describe the methods used and present the final results.

## License

This project is licensed under the GNU General Public License v2.0. See the `LICENSE` file for details.
