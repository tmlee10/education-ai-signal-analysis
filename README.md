# Education Dataset Analysis and AI Signal Interpretation

This repository contains an education dataset analysis using an NCES education dataset and a custom AI-signal interpretation summary.

## Project Overview

The project uses data from the **NCES Digest of Education Statistics, Table 104.10**. The selected dataset compares educational attainment among persons age 25 and over by race/ethnicity.

The analysis focuses on two 2023 attainment indicators:

1. High school completion or higher
2. Bachelor's degree or higher

A Python dumbbell plot is used to compare both indicators across several race/ethnicity categories and show the gap between high school completion and bachelor's degree attainment.

## Repository Structure

```text
education-ai-signal-analysis/
├── data/
│   └── nces_education_attainment_2023_data.csv
├── figures/
│   └── nces_education_attainment_complex_plot.png
├── src/
│   └── nces_education_attainment_complex_plot.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Dataset

Source: NCES Digest of Education Statistics, Table 104.10  
Dataset page: https://nces.ed.gov/programs/digest/d23/tables/dt23_104.10.asp

The dataset includes educational attainment percentages by race/ethnicity and sex across selected years from 1910 through 2023.

## Visualization

The visualization is a dumbbell plot comparing:

- High school completion or higher
- Bachelor's degree or higher

Each category has two plotted endpoints and a labeled attainment gap.

![Education attainment dumbbell plot](figures/nces_education_attainment_complex_plot.png)

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Python script:

```bash
python src/nces_education_attainment_complex_plot.py
```

The script generates the plot from the embedded dataset and saves the output image.

## AI Signal Interpretation

The report also explains custom AI-signal ranges for:

| Signal | Human / Not-AI leaning range | Borderline | AI-leaning range |
|---|---:|---:|---:|
| Perplexity GPT-2 | > 40, stronger if > 60 | 35-45 | < 40 |
| Burstiness | > 0.10, stronger if > 0.20 | -0.05 to 0.10 | <= 0 or negative |
| Vocabulary Richness / TTR | > 0.25-0.30 for longer academic text | 0.18-0.25 | < 0.18 |
| Consensus AI score | < 50%, stronger if < 30% | 50-70% | > 70% |

These ranges are not absolute proof. AI detectors should be treated as signal-based tools and interpreted together with writing context, draft history, citations, and instructor judgment.

## License

This project is provided for academic and educational use.
