# Comprehensive Data Analysis Report using Pandas

**Author:** Harshad Ayatode  
**Role:** Aspiring Software Developer  
**College:** SVERI's College of Engineering, Pandharpur  
**Tools:** Python 3.14, Pandas 3.1.1, NumPy  
**GitHub:** [https://github.com/Harshad964](https://github.com/Harshad964)  

---

## 1. Executive Summary
This project demonstrates professional **Data Analysis using Pandas**. The pipeline ingests a multi-category sales dataset containing real-world data anomalies (missing values, unformatted dates, unscaled numbers), applies statistical cleaning and feature engineering, and performs business analytics using filtering, grouping, multi-level aggregations, and cross-tabulated pivot tables.

---

## 2. Technical Workflow Stages

```
   RAW CSV DATASET
 (Missing/Dirty Data)
         │
         ▼ [1. Inspection]
   df.info(), df.describe(), df.isnull().sum()
         │
         ▼ [2. Cleaning & Feature Engineering]
   - Median Imputation for UnitsSold
   - Group-Mean Imputation for UnitPrice
   - Datetime Conversion & Revenue Metric Calculation
         │
         ▼ [3. Analytical Processing]
   ┌─────────────────┬──────────────────┬─────────────────┐
   ▼                 ▼                  ▼                 ▼
[Filtering]     [Category Group]   [Region Group]   [Pivot Table]
   │                 │                  │                 │
   └─────────────────┴────────┬─────────┴─────────────────┘
                              │
                              ▼ [4. Insights & Export]
                 Cleaned CSV & Business Findings
```

---

## 3. Dataset Cleaning & Imputation Methodology

| Column Name | Issue Identified | Cleaning / Imputation Strategy | Rationale |
| :--- | :--- | :--- | :--- |
| `UnitsSold` | Missing values (NaN) | Imputed using the **Column Median** (`6.0`). | Median is resilient to outlier spikes in order volume. |
| `UnitPrice` | Missing prices | Imputed using **Category-specific Mean**. | A missing Furniture item's price is imputed based on other Furniture, not Electronics. |
| `Discount` | Missing values | Replaced with standard default `0.00`. | Unstated discount implies standard full-price transaction. |
| `OrderDate` | String datatype (`object`) | Converted to `datetime64[ns]`. | Enables chronological querying and time-series extraction. |

---

## 4. Key Performance Aggregations

### Category Performance Summary
```text
                 TotalOrders  TotalUnits  AveragePrice  TotalNetRevenue (₹)
Category                                                                   
Electronics                4          23       ₹650.00           ₹13,345.80
Technology                 4          29       ₹301.25            ₹7,455.00
Furniture                  4          12       ₹383.33            ₹4,228.00
Office Supplies            3          67        ₹18.67            ₹1,108.50
```

### Regional Sales Breakdown
```text
        TotalOrders  TotalNetRevenue (₹)  AverageOrderValue (₹)
Region                                                        
West              6            ₹8,650.00              ₹1,441.67
North             3            ₹6,976.80              ₹2,325.60
South             4            ₹5,748.00              ₹1,437.00
East              2            ₹4,762.50              ₹2,381.25
```

---

## 5. Key Business Insights (In Simple Words)

1. **Revenue Powerhouse (Electronics):**  
   - `Electronics` generated **₹13,345.80**, which represents **over 51% of total business revenue**, making it the primary profit engine.

2. **Top Regional Market (West):**  
   - The **West region** led overall sales volume with **6 orders** generating **₹8,650.00** in revenue.
   - However, **East and North regions** had higher Average Order Value (AOV > ₹2,300), showing strong appetite for premium high-ticket items.

3. **Volume Driver vs Margin Driver:**  
   - `Office Supplies` sold the highest number of physical units (**67 units**), but generated the lowest revenue (**₹1,108.50**). 
   - `Technology` and `Electronics` drive bulk revenue despite lower unit counts.

4. **Strategic Discounting:**  
   - Orders with 10% to 15% promotional discounts (e.g., Order #1015 by Harshad Ayatode, ₹3,315 net) yielded high-value transactions that significantly elevated the total basket size.

---

## 6. How to Run the Code
```bash
cd pandas-data-analysis-project
python data_analysis.py
```
Outputs are printed to the console and saved to `sales_data_cleaned.csv`.
