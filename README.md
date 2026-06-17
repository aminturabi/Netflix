# Netflix Content & Platform Strategy Analysis

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-orange.svg)](https://pandas.pydata.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7%2B-green.svg)](https://matplotlib.org/)
[![ReportLab](https://img.shields.io/badge/ReportLab-4.0%2B-red.svg)](https://www.reportlab.com/)

An end-to-end, industry-grade data analytics and strategic planning project analyzing Netflix's global content library (movies and TV shows up to mid-2021). 

This repository is structured as a professional engineering project, separating concerns across modular Python scripts (`src/`) for data cleaning, statistical analysis, and customized matplotlib visualizations, wrapped in an interactive Jupyter Notebook (`notebooks/`) and a multi-page executive PDF report (`reports/`).

---

## Project Architecture

```text
Netflix-Data-Analysis/
│
├── data/
│   └── netflix_titles.csv       # Source Netflix catalog dataset (8,807 rows)
│
├── notebooks/
│   └── netflix_analysis.ipynb   # Executable portfolio notebook (Modular imports & insights)
│
├── src/
│   ├── data_cleaning.py         # Raw cleaning pipeline, anomaly fixes, and datetime extraction
│   ├── analysis.py              # Aggregations, rankings, statistics, and outlier detection
│   ├── visualization.py         # Custom themed Matplotlib plots (No Seaborn)
│   └── utils.py                 # Paths, custom loggers, and system utility helpers
│
├── dashboard/
│   ├── README.md                # Design specs for the interactive PowerBI dashboard
│   └── powerbi.pbix             # PowerBI desktop template/placeholder
│
├── images/
│   └── *.png                    # 20 high-resolution generated visualization charts
│
├── reports/
│   ├── generate_report.py       # Programmatic ReportLab PDF compilation script
│   └── report.pdf               # Compiled executive-ready multi-page report
│
├── README.md                    # Main portfolio documentation (this file)
│
├── requirements.txt             # Project dependencies list
│
└── .gitignore                   # Version control exclusions
```

---

## How to Install and Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/Netflix-Data-Analysis.git
   cd Netflix-Data-Analysis
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Generate the visualizations and run the Jupyter notebook:**
   Open the notebook in Jupyter Lab or VS Code and run all cells:
   ```bash
   jupyter notebook notebooks/netflix_analysis.ipynb
   ```

4. **Generate the PDF Executive Report:**
   Run the compilation script:
   ```bash
   python reports/generate_report.py
   ```
   The polished document will be compiled at `reports/report.pdf`.

---

## Data Cleaning & Preprocessing Improvements

To ensure accurate downstream statistical calculations and prevent visual distortion, the cleaning pipeline (`src/data_cleaning.py`) implements the following improvements:

1. **Louis C.K. Duration Anomaly Correction:**
   Identified records (show IDs `s5542`, `s5795`, `s5814`) where the movie runtime in minutes (e.g., `"74 min"`) was incorrectly populated in the `rating` column, leaving the `duration` column null. The pipeline moves the values to `duration` and marks their rating as `"Unknown"`.
2. **Missing Value Imputation:**
   Imputes missing values in `director`, `cast`, `country`, and `rating` with `"Unknown"` to retain entries during groupings, while dropping rows with missing values in `date_added` or converting to standard datetime (`NaT`) safely.
3. **Datetime Parsing & Normalization:**
   Converts string dates (e.g. `"September 25, 2021"`) to a standard datetime format and extracts numerical added `year` and `month` variables.
4. **Structured Runtimes:**
   Parses strings (e.g., `"90 min"`, `"3 Seasons"`) into structured integer columns: `duration_minutes` for Movies and `duration_seasons` for TV Shows.
5. **Exploded Multi-Value Fields:**
   Implemented a `split_and_explode()` utility to correctly handle entries containing comma-separated lists of countries, actors, directors, or genres. This ensures counts reflect actual occurrences in joint productions rather than counting joint lists as single unique strings.

---

## Core Findings & Business Insights

Here is a summary of the key findings from the 20 exploratory visualizations generated under `images/`:

### 1. Catalog Split (Movies vs TV Shows)
* **What it shows:** Movies represent **69.6%** of the catalog, while TV Shows comprise **30.4%**.
* **Strategic Implication:** Movies are low-friction viewer acquisition tools. However, TV Shows are critical for subscriber retention. Increasing TV show acquisition helps reduce user churn by building long-term series engagement.
* **Plot Reference:** ![Catalog Split](images/movie_vs_tvshow_pie.png)

### 2. The Trend of Declining Movie Runtimes
* **What it shows:** The average runtime of movies has steadily declined from ~110 minutes in 2000 to ~95 minutes in 2021.
* **Strategic Implication:** Viewer attention spans are shrinking, and audiences favor shorter, tighter content. Netflix should prioritize commissioning movies in the 90-100 minute range to optimize completion rates and control production costs.
* **Plot Reference:** ![Movie Duration Trend](images/average_movie_duration.png)

### 3. Geographical Production Specialization
* **What it shows:** Production volume differs heavily by geography. India is a movie-dominant market (98%+ Movies), whereas Japan and South Korea are TV-dominant hubs (Anime and K-Dramas).
* **Strategic Implication:** Content budgets must be deployed regionally based on creative specialization. Partner with film studios in India, but dedicate local budgets to episodic TV series in Japan and South Korea.
* **Plot Reference:** ![Country vs Type](images/country_vs_type.png)

---

## Advanced Analysis & Outlier Detection

- **Correlation Analysis:** Correlation calculations show no strong relationship between `release_year` and `year_added` (0.11), indicating that catalog additions are heavily skewed toward contemporary contents, regardless of when they were licensed.
- **Outlier Detection:** 
  - Standard movie runtimes occupy a box between 45 and 145 minutes. Outliers include short film compilations (<45 min) and long Indian historical dramas (e.g. *Lagaan*, *Jodhaa Akbar* >200 min).
  - TV show outliers are long-running legacy series like *Grey's Anatomy* (17 seasons) and *Supernatural* (15 seasons) that act as crucial catalog anchors.
  - **Plot Reference:** ![Outlier Boxplots](images/outlier_boxplots.png)

---

## Proposed Machine Learning Projects

The cleaned dataset serves as a foundational layer for several AI/ML projects:
### 1. Implemented Content-Based Recommender System
- **Objective:** Surface highly personalized recommendations for similar Movies or TV Shows based on a queried title.
- **Implementation:** Built in [recommendation.py](file:///d:/All/Projects/Netflix-Data-Analysis/src/recommendation.py). It combines `description`, `listed_in` (genres), `cast` (actors), and `director` into a metadata text soup. It uses Scikit-Learn's `TfidfVectorizer` to convert text to vectors and calculates pairwise cosine similarity scores using `linear_kernel`.
- **Demonstration:** Evaluated on *Blood & Water* (returns mystery teen dramas like *Elite* and *Ganglands*) and *Dick Johnson Is Dead* (returns family-themed comedies/documentaries), proving high contextual alignment.
- **Business Impact:** Directly drives platform watch time, improving user retention and reducing subscription churn.
### 2. Multi-Label Genre Classification
- **Objective:** Automatically assign appropriate genre tags to newly acquired scripts or synopses.
- **Approach:** Train an NLP classifier (LSTM or fine-tuned DistilBERT) on the content descriptions to output multi-label probability arrays corresponding to the 40+ Netflix genre categories.
- **Business Impact:** Streamlines content ingestion and cataloging operations.

### 3. TV Show Season Survival Classifier
- **Objective:** Predict if a newly proposed TV Series is likely to survive to Season 3, or face early cancellation.
- **Approach:** Build an XGBoost or Random Forest binary classifier using metadata (assigned budget class, target country, lead actor scores, director ratings, and genre combination complexity) to predict lifespan.
- **Business Impact:** De-risks expensive greenlighting decisions and optimizes capital allocation.

### 4. Cast-Director Collaborative Network Graphs
- **Objective:** Map and cluster talent relationships to discover highly productive or successful creative pairings.
- **Approach:** Perform Network Analysis using `NetworkX` where nodes represent talent (actors/directors) and edges represent shared projects. Apply Community Detection algorithms (e.g., Louvain method).
- **Business Impact:** Advises casting directors on creative chemistry and highlights high-potential, lower-cost casting combinations.

### 5. Regional Genre Demand Forecaster
- **Objective:** Identify content gaps in specific country markets before licensing or producing local originals.
- **Approach:** Train an ARIMA or Prophet Time Series Forecasting model on monthly genre additions by country to project regional catalog saturation levels.
- **Business Impact:** Identifies underserved local genres (e.g., Comedy in LATAM, Sci-Fi in APAC), allowing acquisition teams to acquire targeted licenses before competitors.
