# CSGO KDA & Emotion Analysis

## Overview
This project analyzes a dataset of 300 Counter-Strike: Global Offensive (CS:GO) players to explore the relationship between player performance and self-reported emotions. The goal is to demonstrate data cleaning, manipulation, and visualization skills using Python and pandas.

Specifically, the project:
- Computes **KDA (Kills + Assists / Deaths)** for each match.
- Examines correlations between KDA and eight emotions: Amusement, Excitement, Joy, Pride, Anger, Fear, Overwhelm, and Stress.
- Visualizes mean KDA across emotion levels.
- Produces a correlation bar chart to summarize relationships.

---

## Files

| File | Description |
|------|-------------|
| `analysis.py` | Python script that loads the CSV, computes KDA, analyzes correlations, and generates plots. |
| `matches_clean.csv` | Cleaned dataset used in the analysis (participant ID, KDA, and emotion columns). |

---

## How to Run

1. Ensure **Python 3.x** is installed along with the libraries:
   ```bash
   pip install pandas matplotlib
