# TasteMatch

[Open the project guide](https://daksh1511.github.io/tastematch/) · [View comparison data](docs/comparison.csv) · [Read the Python analysis](docs/analysis.py)

## How often does a constrained recipe search return nothing?

TasteMatch uses preferences and ingredient constraints to narrow a recipe search. Each suggestion can point back to review evidence, and some requests end with an empty list.

## Architecture

Food.com recipes and reviews → normalized ingredients → sparse and semantic retrieval → constraint screening → reranking and attributed results

Python, SQLite, TF-IDF, sentence transformers, NLP, retrieval, pytest

## Data and method

The experiment used a sample of 7,500 Food.com recipes, seed 42 and MiniLM embeddings. It separated 12 development cases from 60 held-out synthetic requests. All timings here belong to that sample.

The comparison uses the same 60 requests for TF-IDF, semantic search and the full system. The 95th percentile is the 57th fastest timing for each method. An empty response can be appropriate when no recipe meets the constraints.

## 95th percentile latency in the saved run

| Group | ms |
| --- | --- |
| tfidf | 646.92 |
| semantic | 33.2 |
| full | 156.15 |

We separated empty responses by query type and compared each method’s tail latency.

The full system returned 255 results across 60 requests. Six requests returned nothing. Five were designed to be impossible, and one asked for a relative nutrition change.

## Limits and next test

Synthetic expectations measure behavior under authored cases. Preference proxies do not measure human satisfaction. Ingredient rules do not guarantee allergen safety. Recorded latency belongs to the older sample.

Collect blinded relevance judgments for the current catalog and compare nDCG at five with paired query intervals.

## Project credit

TasteMatch is a team project. This analysis by Daksh Prajapati focuses on retrieval quality, empty responses and latency.

This case study includes an independent Python analysis of aggregate results or synthetic examples. The team’s original source files and raw datasets are excluded.

## Run the analysis

From the repository root, use Python 3.10 or later. No extra packages, accounts or API keys are required.

```sh
python3 docs/analysis.py
```

The script checks the comparison or demonstrates the method locally. The original model training and data collection are outside its scope.
