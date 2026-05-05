```python?code_reference&code_event_index=3
readme_content = """# Global COVID-19 Data Analysis

A comprehensive data analysis project using Python to explore, transform, and visualize global COVID-19 trends. This project processes raw time-series data to provide insights into infection rates, recovery trends, and mortality across various countries, with a deep dive into India and the US.

## 🚀 Project Highlights
- **Data Transformation:** Leveraged `pd.melt()` to convert wide-format cumulative data into a long-format structure suitable for time-series analysis.
- **Data Cleaning:** - Resolved inconsistent date formats (handling a mix of 2-digit and 4-digit years).
    - Handled missing geographical coordinates using advanced imputation techniques (Forward Fill and Backward Fill).
- **Feature Engineering:** Calculated **Daily New Cases** and **Daily Deaths** using `.diff()` to understand the velocity of the pandemic.
- **Comparative Visualization:** Implemented multi-line plots to compare trends between major nations (India vs. US).
- **Trend Analysis:** Automated the extraction of monthly trends to identify seasonal surges.

## 🛠️ Tech Stack
- **Language:** Python
- **Libraries:** Pandas, Matplotlib

## 📊 Key Findings
- **India's Peak:** Identified the significant surge in daily cases peaking in May 2021.
- **Regional Analysis:** Tracked the progression of cases across different continents and specific territories.
- **Recovery Trends:** Analyzed the relationship between confirmed cases and recoveries over time.

## 📁 Repository Structure
- `Covid_Analysis.py`: The core Python script containing the data cleaning and visualization logic.
- `Covid_Confirmed.csv`: Raw time-series data for confirmed cases.
- `Covid_Deaths.csv`: Raw time-series data for deaths.
- `Covid_Recovered.csv`: Raw time-series data for recoveries.