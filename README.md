# Tourist Attractions Data Analysis and Recommendation System

## Overview

This project is a Python-based data analysis and recommendation system focused on tourist attractions.
It covers the complete workflow from data collection (web scraping) to data analysis, visualization,
and recommendation generation.

The project analyzes attraction-related data such as ratings, review counts, guide counts,
and geographic distribution, and produces statistical insights and ranked recommendation results.

---

## Project Structure

```
python_project/
├── Attractions/
│   ├── merge_output.py
│   ├── attraction_distribution.py
│   ├── attraction_city_distribution_pie.py
│   ├── top10_attractions_by_guide_count.py
│   ├── rating_count_vs_score.py
│   ├── rating_city_distribution.py
│   ├── rating_percentage.py
│   └── ...
│
├── Data/
│   └── Zhejiang/
│       ├── *.csv
│       └── *.json
│
├── Recommend/
│   └── recommendation.py
│
├── Spider/
│   ├── spider_main.py
│   └── ...
│
└── README.md
```

---

## Data Pipeline

1. Web scraping scripts collect tourist attraction data from online platforms.
2. Raw data is stored in structured formats (CSV / JSON) and organized by region.
3. Analysis scripts perform statistical analysis and generate visualizations.
4. Recommendation scripts generate ranked attraction lists based on multiple metrics.

---

## Usage

### Environment Setup

Ensure Python 3.7 or higher is installed.

```bash
pip install pandas matplotlib requests beautifulsoup4
```

---

### Run the Web Scraper

```bash
cd Spider
python spider_main.py
```

Scraped data will be saved under the `Data/` directory.

---

### Run Data Analysis

```bash
cd Attractions
python merge_output.py
python top10_attractions_by_guide_count.py
python rating_count_vs_score.py
```

---

### Run Recommendation Module

```bash
cd Recommend
python recommendation.py
```

---

## Technology Stack

- Python
- requests
- BeautifulSoup
- pandas
- matplotlib
- CSV / JSON

---

## License

This project is intended for learning and research purposes.
