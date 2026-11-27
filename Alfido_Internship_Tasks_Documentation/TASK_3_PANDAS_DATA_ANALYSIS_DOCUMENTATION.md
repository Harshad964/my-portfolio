# ALFIDO TECH INTERNSHIP - TASK 3 SUBMISSION REPORT
## Topic: Data Analysis and Business Intelligence using Pandas

---

### 👨‍💻 Student Information
- **Student Name:** Harshad Shashikant Ayatode
- **College:** SVERI's College of Engineering, Pandharpur
- **Degree:** B.Tech in Computer Science & Engineering (Class of 2027)
- **Role:** Python / Software Developer Intern
- **GitHub Profile:** [https://github.com/Harshad964](https://github.com/Harshad964)
- **Task GitHub Repository Link:** [https://github.com/Harshad964/my-portfolio/tree/main/pandas-data-analysis-project](https://github.com/Harshad964/my-portfolio/tree/main/pandas-data-analysis-project)

---

### 1. Objective & Requirements
- Load and inspect raw retail sales CSV data.
- Detect and clean missing, unformatted, and anomalous data.
- Apply advanced data manipulation techniques (filtering, grouping, aggregation, and pivot tables).
- Synthesize actionable business intelligence insights in clear, simple language.

---

### 2. Architecture & Data Cleaning Methodology
1. **Inspection (`info()`, `isnull().sum()`):** Detected missing values in `UnitsSold`, `UnitPrice`, and `Discount`.
2. **Median Imputation (`UnitsSold`):** Imputed nulls with column median (`6.0`) to avoid skew from volume spikes.
3. **Category-Grouped Mean (`UnitPrice`):** Calculated mean prices within each product category to fill missing price tags accurately.
4. **Feature Engineering:**
   - $\text{GrossRevenue} = \text{UnitsSold} \times \text{UnitPrice}$
   - $\text{NetRevenue} = \text{GrossRevenue} \times (1 - \text{Discount})$
5. **Cross-Tabulation:** Constructed a 2D Pivot Table measuring regional revenue across all product categories.

---

### 3. Core Source Code Snippet (`data_analysis.py`)

```python
import pandas as pd

# Load dataset
df = pd.read_csv("sales_data_raw.csv")

# Impute missing values
df['UnitsSold'] = df['UnitsSold'].fillna(df['UnitsSold'].median()).astype(int)
df['UnitPrice'] = df.groupby('Category')['UnitPrice'].transform(lambda x: x.fillna(x.mean()))
df['Discount'] = df['Discount'].fillna(0.0)

# Feature engineering
df['NetRevenue'] = (df['UnitsSold'] * df['UnitPrice'] * (1 - df['Discount'])).round(2)

# Grouping & Aggregation
category_summary = df.groupby('Category').agg(
    TotalOrders=('OrderID', 'count'),
    TotalUnits=('UnitsSold', 'sum'),
    TotalNetRevenue=('NetRevenue', 'sum')
).sort_values(by='TotalNetRevenue', ascending=False)
```

---

### 4. Verified Execution Output & Aggregations

```text
================================================================================
 STEP 3: FILTERING, GROUPING & AGGREGATIONS
================================================================================

--- [1. Filtered High-Value Orders (NetRevenue > ₹1,500) | 8 Records] ---
    OrderID     CustomerName     Category  UnitsSold  NetRevenue
0      1001     Aarav Sharma  Electronics          4     ₹1,710.0
4      1005       Ananya Sen  Electronics          6     ₹4,335.0
10     1011  Siddharth Mehta  Electronics          7     ₹4,804.8
14     1015  Harshad Ayatode   Technology          6     ₹3,315.0

--- [2. Performance Metrics by Category] ---
                 TotalOrders  TotalUnits  AveragePrice  TotalNetRevenue (₹)
Category                                                                   
Electronics                4          23       ₹650.00           ₹13,345.80
Technology                 4          29       ₹301.25            ₹7,455.00
Furniture                  4          12       ₹383.33            ₹4,228.00
Office Supplies            3          67        ₹18.67            ₹1,108.50

--- [3. Regional Sales Performance] ---
        TotalOrders  TotalNetRevenue (₹)  AverageOrderValue (₹)
Region                                                        
West              6            ₹8,650.00              ₹1,441.67
North             3            ₹6,976.80              ₹2,325.60
South             4            ₹5,748.00              ₹1,437.00
East              2            ₹4,762.50              ₹2,381.25

================================================================================
 STEP 4: BUSINESS INSIGHTS & TAKEAWAYS
================================================================================
1. Total Generated Net Revenue: ₹26,137.30
2. Star Performing Category: 'Electronics' contributing ₹13,345.80 (51.1% of total).
3. Leading Regional Market: 'West' Region leading with ₹8,650.00 (33.1% share).
4. Volume vs Value Driver: 'Office Supplies' moves highest unit volume (67 units), but 'Electronics' and 'Technology' drive 80%+ of revenue margins.
```

---

### 5. Task Submission Links
- **Task GitHub URL:** [https://github.com/Harshad964/my-portfolio/tree/main/pandas-data-analysis-project](https://github.com/Harshad964/my-portfolio/tree/main/pandas-data-analysis-project)
- **Direct Script Link:** [https://github.com/Harshad964/my-portfolio/blob/main/pandas-data-analysis-project/data_analysis.py](https://github.com/Harshad964/my-portfolio/blob/main/pandas-data-analysis-project/data_analysis.py)
