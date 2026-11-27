# Pandas Data Analysis & Business Intelligence Project

**Author:** Harshad Ayatode  
**GitHub:** [https://github.com/Harshad964](https://github.com/Harshad964)  
**Tools:** Python 3.14, Pandas 3.1.1, NumPy  

---

## 📌 Project Overview
A complete hands-on demonstration of **Data Analysis using Pandas**. The project ingests an uncleaned retail dataset, fixes missing/corrupt values with statistical imputations, engineers financial performance metrics, groups and aggregates key business KPIs, and surfaces actionable business insights.

---

## 🚀 Key Stages & Techniques
- **Data Inspection:** `df.head()`, `df.info()`, `df.describe()`, `df.isnull().sum()`
- **Missing Value Imputation:** Statistical median and category-grouped mean imputations.
- **Type Conversions:** `astype(int)` and `pd.to_datetime()`.
- **Feature Engineering:** Automated generation of `GrossRevenue` and `NetRevenue` accounting for discounts.
- **Advanced Querying:** Multi-condition filtering (`df[df['NetRevenue'] > 1500]`).
- **Grouping & Aggregation:** `.groupby(['Category', 'Region']).agg(...)`.
- **Pivot Tables:** `pd.pivot_table()` for cross-tabulation of Regional Category sales.

---

## 📂 Project Directory
```
pandas-data-analysis-project/
├── sales_data_raw.csv         # Original dataset with missing values
├── sales_data_cleaned.csv     # Cleaned and engineered dataset
├── data_analysis.py           # Complete commented Python script
├── README.md                  # Project overview and instructions
└── DOCUMENTATION.md           # In-depth analytical documentation
```

---

## 💻 How to Run
```bash
python data_analysis.py
```
