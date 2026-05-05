# 📊 COVID-19 Data Analysis Project

## 📌 Overview

This project performs **data analysis and visualization of COVID-19 datasets** using Python. It focuses on extracting insights such as confirmed cases, deaths, recoveries, trends, and comparative analysis between countries.

The analysis includes:

* Data cleaning and preprocessing
* Handling missing values
* Time-series analysis
* Country-wise and state-wise comparisons
* Visualization of trends and patterns

---

## 📂 Dataset

The project uses three datasets:

* `Covid_Confirmed.csv` → Confirmed COVID-19 cases
* `Covid_Deaths.csv` → Death cases
* `Covid_Recovered.csv` → Recovered cases

These datasets contain:

* Country/Region
* Province/State
* Latitude & Longitude
* Time-series data (daily records)

---

## ⚙️ Technologies Used

* Python 🐍
* Pandas 📊
* Matplotlib 📈

---

## 🚀 Features & Analysis

### 1. 🌍 Country-wise Analysis

* Aggregates total confirmed cases by country
* Displays top 10 most affected countries

### 2. 🇦🇺 State-wise Analysis (Australia)

* Filters and analyzes COVID-19 cases by state
* Visualizes state-level impact

### 3. 🧹 Data Cleaning

* Identifies missing values
* Fills missing latitude & longitude values using mean values
* Handles missing time-series data using:

  * Forward Fill
  * Backward Fill

### 4. 📅 Time-Series Analysis

* Converts cumulative cases into daily cases
* Identifies peak infection day
* Visualizes daily case trends (India)

### 5. 🇮🇳 India-Specific Insights

* Daily confirmed cases
* Recovery rate over time
* Monthly peak case analysis

### 6. 🔄 Data Transformation

* Uses **melt()** to unpivot datasets
* Merges confirmed, recovered, and death datasets into a unified dataset

### 7. 📊 Comparative Analysis

* Compares COVID-19 trends between:

  * India 🇮🇳
  * US 🇺🇸

---

## 📈 Visualizations

The project generates multiple plots:

* Bar charts for top countries
* State-level comparisons
* Line graphs for daily cases
* Recovery rate trends
* Monthly peak analysis
* Country comparison plots

---

## 🛠️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/hit-esh-d/Global-COVID-19-Data-Analysis-Trend-Visualization.git
cd covid-analysis
```

### 2. Install dependencies

```bash
pip install pandas matplotlib
```

### 3. Run the script

```bash
python Covid_Analysis.py
```

---

## 📌 Key Insights

* Identifies countries with highest COVID-19 impact
* Tracks infection trends over time
* Highlights peak periods of infection
* Provides recovery rate analysis
* Enables comparison between countries

---

## ⚠️ Notes

* Ensure CSV files are in the same directory as the script
* Dataset columns must match expected format
* Some warnings may appear due to in-place operations in pandas

---

## 📧 Contact

For any questions or suggestions, feel free to reach out.

---

## ⭐ Acknowledgements

* Public COVID-19 datasets
* Python data analysis libraries

---

## 📜 License

This project is open-source and available under the MIT License.
