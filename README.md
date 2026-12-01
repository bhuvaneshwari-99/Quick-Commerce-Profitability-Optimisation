# 📊 Quick-Commerce Profitability Optimisation
 
**An End-to-End Data Analytics Project using Databricks SQL, Python, Statistics, Machine Learning and Power BI**

> Analysing nearly one million quick-commerce orders to understand profitability, identify loss-making patterns and recommend data-driven business strategies.

---

## 📌 1. Project Overview

Quick-commerce platforms promise customers fast delivery of groceries and everyday essentials. However, every order comes with costs such as delivery expenses and customer discounts.

A high number of orders does not necessarily mean a business is profitable. Some orders may generate negative contributions when the basket value is low, the delivery distance is high or discounts are excessive.

In this project, I analysed **947,752 quick-commerce orders** to understand the factors affecting order-level profitability.

I used **Databricks SQL** for querying and business analysis, Python for data cleaning and exploratory analysis, statistical techniques to investigate relationships, Logistic Regression for historical loss classification, and Power BI to communicate business insights.

### 🎯 Main objective

To answer one important business question:

**How can a quick-commerce business identify loss-making orders, understand the factors behind them and evaluate strategies to improve order-level profitability?**

### 🛠️ Tools and Technologies

| Tool | Purpose |
|---|---|
| Databricks | Data workspace and SQL analysis |
| SQL | Business queries, aggregations, CTEs and window functions |
| Python | Data cleaning and analysis |
| Pandas & NumPy | Data manipulation |
| Matplotlib & Seaborn | Data visualisation |
| SciPy | Statistical analysis and hypothesis testing |
| Scikit-learn | Logistic Regression classification |
| Power BI | Interactive business dashboard |
| Excel | Initial data inspection |

---

## 🏢 2. Business Problem

Imagine a customer places an order worth ₹150.

The order has:
- Order value: ₹150
- Delivery cost: ₹35
- Customer discount: ₹20

The simplified order-level profit is:

`150 - 35 - 20 = ₹95`

Now imagine another customer places an order worth ₹60, with a delivery cost of ₹45 and a discount of ₹25.

The simplified order-level profit becomes:

`60 - 45 - 25 = -₹10`

The second order generates a negative contribution under this project's calculation.

This raises several business questions:

1. How many orders are loss-making?
2. Which companies and cities have higher loss percentages?
3. Does delivery distance affect delivery cost?
4. How do low basket values and discounts affect profitability?
5. Can we identify historical loss-making orders using machine learning?
6. What pricing strategies could potentially improve profitability?

These questions formed the foundation of the project.

---

## 📂 3. Dataset Overview

The project uses a quick-commerce order-level dataset containing:

- **947,752 order records**
- **8 quick-commerce platforms**
- **12 cities**
- **21 populated data columns**

### Important dataset columns

| Column | Description |
|---|---|
| Order_ID | Unique order identifier |
| Company | Quick-commerce platform |
| City | City where the order was placed |
| Customer_Age | Customer age |
| Order_Value | Total value of the order |
| Delivery_Time_Min | Delivery time in minutes |
| Distance_Km | Delivery distance |
| Distance_Bucket | Distance category |
| Items_Count | Number of items ordered |
| Product_Category | Product category |
| Payment_Method | Payment method |
| Customer_Rating | Customer rating |
| Delivery_Cost | Estimated delivery cost |
| Discount_Amt | Discount applied to the order |
| Profit | Calculated order-level profit |
| In_Loss | Binary indicator of a loss-making order |
| Loss_Driver | Category describing the loss pattern |

The dataset also contains age and distance-related categories, discount indicators and delivery partner ratings.

### Important financial assumption

The dataset's profitability calculation is treated as:

`Profit = Order_Value - Delivery_Cost - Discount_Amt`

This is a simplified order-level contribution proxy.

It does not represent complete company net profit because the dataset does not provide all business expenses, such as product procurement costs, commissions, packaging and overheads.

---

# 🔄 4. Project Workflow

The project follows a complete data analytics workflow.

```text
Business Understanding
        |
        v
Dataset Inspection
        |
        v
Data Cleaning using Python
        |
        v
Databricks SQL Analysis
        |
        v
Exploratory Data Analysis
        |
        v
Statistical Analysis
        |
        v
Machine Learning
        |
        v
Pricing Scenario Simulation
        |
        v
Power BI Dashboard
        |
        v
Business Recommendations
```

---

# 🧹 5. Data Understanding and Cleaning – Python

Before performing business analysis, I inspected the dataset to understand its structure and quality.

### What I performed

1. Loaded the dataset using Pandas.
2. Checked the number of rows and columns.
3. Inspected column names and data types.
4. Examined missing values.
5. Checked duplicate records and duplicate Order IDs.
6. Validated numerical columns.
7. Investigated unusual values.
8. Checked the consistency of the profitability calculation.

### Libraries used

```python
import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns
```

### Initial inspection

```python
df.head()
df.shape
df.info()
df.describe()
df.isnull().sum()
df.duplicated().sum()
```

### Why was data cleaning important?

Incorrect data types, missing values and duplicate records can affect business calculations.

I therefore checked data quality before calculating profitability KPIs or building the classification model.

**Output:** A cleaned and validated dataset prepared for further analysis.

---

# 💻 6. SQL Analysis Using Databricks [Databricks](https://dbc-1e760aee-5fbd.cloud.databricks.com/editor/queries/2106386054437119?o=7474658369276582)


<img width="1911" height="963" alt="Screenshot 2026-11-29 164016" src="https://github.com/user-attachments/assets/4fec3c37-8bef-4574-b0e7-c697e98e255c" />



Databricks was used as the SQL environment for analysing the quick-commerce dataset.

I worked with SQL queries to transform raw order information into business insights.

The SQL analysis covered beginner, intermediate and advanced concepts.

## 6.1 Basic SQL Analysis

I started by understanding the dataset.

Example:

```sql
SELECT *
FROM quick_commerce
LIMIT 10;
```

### Business questions answered

- What are the different quick-commerce companies?
- How many cities are present?
- What is the total number of orders?
- How many orders are profitable?
- How many orders are loss-making?
- What is the overall loss percentage?

Example:

```sql
SELECT
    COUNT(*) AS total_orders,
    SUM(In_Loss) AS loss_orders,
    COUNT(*) - SUM(In_Loss) AS profitable_orders,
    ROUND(
        SUM(In_Loss) * 100.0 / COUNT(*), 2
    ) AS loss_percentage
FROM quick_commerce;
```

## 6.2 Company-Level Profitability

I analysed how profitability varied across different quick-commerce platforms.

```sql
SELECT
    Company,
    COUNT(*) AS total_orders,
    SUM(In_Loss) AS loss_orders,
    ROUND(
        SUM(In_Loss) * 100.0 / COUNT(*), 2
    ) AS loss_percentage,
    ROUND(AVG(Profit), 2) AS average_profit
FROM quick_commerce
GROUP BY Company
ORDER BY loss_percentage DESC;
```

**Business purpose:** Identify platforms with higher proportions of loss-making orders.

## 6.3 Distance-Based Analysis

I analysed the relationship between delivery distance and order profitability.

```sql
SELECT
    Distance_Bucket,
    COUNT(*) AS total_orders,
    ROUND(AVG(Delivery_Cost), 2) AS avg_delivery_cost,
    ROUND(AVG(Profit), 2) AS avg_profit,
    SUM(In_Loss) AS loss_orders
FROM quick_commerce
GROUP BY Distance_Bucket
ORDER BY avg_delivery_cost DESC;
```

**Business purpose:** Understand whether longer delivery distances are associated with higher delivery expenses and lower profitability.

## 6.4 CTE Analysis

I used Common Table Expressions to make multi-step SQL queries easier to read and maintain.

Example:

```sql
WITH company_analysis AS (
    SELECT
        Company,
        COUNT(*) AS total_orders,
        SUM(In_Loss) AS loss_orders,
        AVG(Profit) AS avg_profit
    FROM quick_commerce
    GROUP BY Company
)

SELECT
    Company,
    total_orders,
    loss_orders,
    ROUND(
        loss_orders * 100.0 / total_orders, 2
    ) AS loss_percentage,
    ROUND(avg_profit, 2) AS avg_profit
FROM company_analysis
ORDER BY loss_percentage DESC;
```

## 6.5 Window Functions

I used window functions to rank companies and orders without losing individual records.

Concepts practised:

- RANK()
- DENSE_RANK()
- ROW_NUMBER()
- AVG() OVER()
- NTILE()

Example:

```sql
SELECT
    Company,
    Order_ID,
    Profit,
    ROW_NUMBER() OVER (
        PARTITION BY Company
        ORDER BY Profit ASC
    ) AS loss_rank
FROM quick_commerce;
```

**Business purpose:** Identify the most loss-making orders within each company.

### SQL concepts covered

| Level | Concepts |
|---|---|
| Beginner | SELECT, WHERE, DISTINCT, ORDER BY |
| Intermediate | GROUP BY, HAVING, CASE, aggregate functions |
| Advanced | CTEs, subqueries, JOINs and window functions |

**Output:** Company-level, city-level, distance-based and order-level profitability analysis.

---

# 📈 7. Exploratory Data Analysis – Python

After SQL analysis, I performed Exploratory Data Analysis to understand the patterns in the data visually.

### Key areas investigated

**1. Order Value Distribution**

Examined how order values were distributed and whether a large number of orders had relatively small basket values.

**2. Profit Distribution**

Investigated the distribution of positive and negative order-level profit.

**3. Company-Level Loss Analysis**

Compared loss percentages across quick-commerce platforms.

**4. City-Level Profitability**

Investigated differences in profitability across cities.

**5. Delivery Distance vs Delivery Cost**

Examined whether delivery expenses increased with distance.

**6. Discount Impact**

Investigated how discounts were associated with order-level profitability.

### Visualisations created

- Histograms
- Bar charts
- Box plots
- Scatter plots
- Correlation heatmaps

Example:

```python
sns.scatterplot(
    data=df_clean,
    x="Distance_Km",
    y="Delivery_Cost"
)

plt.title("Delivery Distance vs Delivery Cost")
plt.show()
```

**Output:** Visual understanding of profitability patterns and potential cost drivers.

---

# 📊 8. Statistical Analysis

I used statistical methods to investigate whether certain patterns in the dataset were supported by statistical evidence.

## 8.1 Spearman Correlation

**Business question:**

Is there a relationship between delivery distance and delivery cost?

```python
from scipy import stats

correlation, p_value = stats.spearmanr(
    df_clean["Distance_Km"],
    df_clean["Delivery_Cost"],
    nan_policy="omit"
)

print("Correlation:", correlation)
print("P-value:", p_value)
```

### Why Spearman?

Spearman correlation measures the strength and direction of a monotonic relationship.

It was used to investigate whether delivery costs tended to increase as delivery distance increased.

## 8.2 Welch's T-Test

**Business question:**

Is the average order value different between profitable and loss-making orders?

```python
from scipy.stats import ttest_ind

loss_orders = df_clean[
    df_clean["In_Loss"] == 1
]["Order_Value"]

profitable_orders = df_clean[
    df_clean["In_Loss"] == 0
]["Order_Value"]

t_stat, p_value = ttest_ind(
    loss_orders,
    profitable_orders,
    equal_var=False,
    nan_policy="omit"
)

print("T-statistic:", t_stat)
print("P-value:", p_value)
```

### Hypotheses

- Null hypothesis (H0): The two groups have equal average order values.
- Alternative hypothesis (H1): The two groups have different average order values.

I used a 0.05 significance level to interpret the result.

**Output:** Statistical evidence to help interpret relationships and group differences.

---

# 🤖 9. Machine Learning – Logistic Regression

I added a machine learning component to investigate whether historical orders could be classified as profitable or loss-making.

### Business question

**Can we classify whether an order is loss-making based on its order and delivery characteristics?**

### Target variable

`In_Loss`

- 0 = Profitable order
- 1 = Loss-making order

### Features

Numerical features:
- Order_Value
- Distance_Km
- Delivery_Cost
- Discount_Amt
- Items_Count

Categorical features:
- Company
- City
- Product_Category
- Payment_Method

I excluded the target and direct outcome-derived fields such as Profit and Loss_Driver.

I also excluded post-delivery ratings and delivery-time information from the proposed pre-delivery prediction feature set.

### Model development workflow

1. Selected features and target variable.
2. Split the dataset into training and testing sets.
3. Used stratified sampling to preserve class proportions.
4. Imputed missing numerical and categorical values.
5. Applied StandardScaler to numerical features.
6. Applied OneHotEncoder to categorical features.
7. Built a preprocessing and Logistic Regression pipeline.
8. Evaluated the model using classification metrics.

### Why Logistic Regression?

Logistic Regression is a classification algorithm suitable for binary outcomes.

It also provides probabilities that can be used to rank orders by their estimated likelihood of belonging to the loss-making class.

### Evaluation metrics

| Metric | What it tells us |
|---|---|
| Accuracy | Overall proportion of correct predictions |
| Precision | How many predicted loss orders were actually loss orders |
| Recall | How many actual loss orders were identified |
| F1-score | Balance between precision and recall |
| ROC-AUC | Ability to distinguish between the two classes |

### High-Risk Order Identification

I used `predict_proba()` to calculate loss-class probabilities.

Orders with an illustrative probability threshold of 70% were extracted for further investigation.

**Important model limitation:** The target is derived from order value, delivery cost and discount amount, which are also among the model features. Consequently, the model may learn the existing profitability rule rather than predict an independent future outcome. It is presented as a historical classification prototype, not a validated real-time predictive system.

---

# 💰 10. Pricing Scenario Simulation

After identifying profitability patterns, I explored potential pricing strategies.

The purpose was to understand how proposed changes could affect order-level contribution if the existing orders remained unchanged.

## Scenario 1: Minimum Order Value

I simulated an additional fee for orders below a proposed ₹299 threshold.

Business question:

Could a minimum basket value or a small-order fee improve the economics of low-value orders?

## Scenario 2: Distance-Based Delivery Fee

I explored proposed additional fees:

| Delivery distance | Proposed additional fee |
|---|---:|
| 0–5 km | ₹0 |
| 5–10 km | ₹10 |
| Above 10 km | ₹20 |

Business question:

Could additional delivery fees help recover some of the extra cost associated with long-distance deliveries?

### Scenario comparison

I compared:

- Existing order-level profit
- Simulated profit after the proposed low-value fee
- Simulated profit after the proposed distance-based fee

**Important:** These are illustrative financial simulations. They assume customers continue placing the same orders. They do not account for changes in conversion, cancellations, order volume or repeat purchases.

A real business should validate these ideas through controlled A/B testing.

---

# 📊 11. Power BI Dashboard

The final stage of the project was to present the analysis in Power BI.

I organised the dashboard into three pages to make the findings easy for business stakeholders to understand.

## Page 1 – Executive Profitability Overview

**Purpose:** Understand the overall financial performance of the analysed orders.

KPIs:
- Total Orders
- Loss-Making Orders
- Loss Percentage
- Total Order-Level Profit
- Average Profit per Order
- Total Delivery Cost

Visualisations:
- Profitability by Company
- Loss Driver Distribution
- Order Profit Distribution
- Order Value vs Delivery Cost

## Page 2 – Profitability Drivers

**Purpose:** Investigate the factors associated with loss-making orders.

Visualisations:
- Company-Level Loss Percentage
- City-Level Profitability
- Average Delivery Cost by Distance Bucket
- Loss Percentage by Basket Value
- Profitability by Product Category
- Discount vs Average Profit
- Distance vs Delivery Cost

Slicers:
- Company
- City
- Distance Bucket
- Product Category
- Payment Method

## Page 3 – Risk and Pricing Analysis

**Purpose:** Explore historical loss-risk classifications and proposed pricing scenarios.

Visualisations:
- High-Risk Order Count
- Actual Losses Among High-Risk Orders
- Loss-Risk Probability Distribution
- Confusion Matrix
- High-Risk Order Details
- Pricing Scenario Comparison

### Example DAX measures

```dax
Total Orders =
DISTINCTCOUNT(Orders[Order_ID])
```

```dax
Loss Orders =
CALCULATE(
    [Total Orders],
    Orders[In_Loss] = 1
)
```

```dax
Loss Percentage =
DIVIDE(
    [Loss Orders],
    [Total Orders],
    0
)
```

```dax
Average Profit =
AVERAGE(Orders[Profit])
```

```dax
Total Delivery Cost =
SUM(Orders[Delivery_Cost])
```

**Output:** An interactive dashboard for exploring order-level profitability and the findings from the project.

---

# 💡 12. Business Recommendations

Based on the analysis, I proposed the following business strategies.

| Finding to investigate | Proposed recommendation |
|---|---|
| Low-value orders may have weak contribution | Test a minimum order value or small-order fee |
| Longer distances may increase delivery expenses | Evaluate distance-based delivery charges |
| Discounts reduce order-level contribution | Optimise discount allocation |
| Some order patterns have higher loss risk | Flag and investigate historical high-risk patterns |
| Profitability differs across business segments | Monitor city and company performance |

### My three main recommendations

**1. Improve basket economics**

Test a minimum order value or small-order fee to improve the contribution from low-value orders.

**2. Control delivery expenses**

Evaluate distance-based delivery fees and investigate long-distance orders with negative contribution.

**3. Make data-driven decisions**

Use the Power BI dashboard to monitor profitability and use historical risk classifications to prioritise further investigation.

All proposed changes should be tested before implementation, with customer conversion, order volume, repeat purchases and profit per order monitored together.

---

# ⚠️ 13. Project Limitations

Every analytical project has limitations. I identified the following:

1. The profitability calculation does not include all business expenses.
2. The dataset does not include order dates, so temporal trends cannot be analysed.
3. Customer behaviour and cart abandonment information are unavailable.
4. Pricing simulations assume existing order volumes remain unchanged.
5. The Logistic Regression model uses variables related to the calculation of the target, so it is not independent future-risk validation.
6. The proposed pricing strategies require real-world experimentation.

Understanding these limitations is important because analytical recommendations should be based on what the data can actually support.

---

# 🏁 14. Final Conclusion

Through this project, I applied an end-to-end data analytics workflow to a quick-commerce profitability problem.

I used Python for data preparation and exploratory analysis, Databricks SQL for querying and business analysis, statistical techniques to investigate relationships, Logistic Regression for historical loss classification, pricing simulations to evaluate possible strategies and Power BI to present the findings.

The project helped me understand how raw business data can be transformed into meaningful insights and actionable recommendations.

**My key learning:** Data analysis is not just about writing SQL queries or creating dashboards. It is about understanding a business problem, validating the data, finding meaningful patterns and communicating decisions that can be tested in the real world.

---

# 📁 15. Suggested GitHub Repository Structure

```text
Margin-Console-Quick-Commerce-Analytics/
│
├── README.md
│
├── dataset/
│   └── dataset_source.md
│
├── notebooks/
│   ├── 01_Data_Cleaning_EDA.ipynb
│   ├── 02_Statistical_Analysis.ipynb
│   ├── 03_Logistic_Regression.ipynb
│   └── 04_Pricing_Simulation.ipynb
│
├── databricks_sql/
│   ├── 01_Basic_Analysis.sql
│   ├── 02_Company_City_Analysis.sql
│   ├── 03_Distance_Profitability.sql
│   ├── 04_CTE_Analysis.sql
│   └── 05_Window_Functions.sql
│
├── powerbi/
│   ├── Margin_Console_Dashboard.pbix
│   └── dashboard_screenshots/
│
├── outputs/
│   ├── cleaned_data_sample.csv
│   ├── ml_predictions_sample.csv
│   └── pricing_scenario_comparison.csv
│
└── requirements.txt
```

This is a suggested structure. Include only files and folders that are actually present in your repository.

---

# 🚀 16. How to Run the Project

### Step 1 – Get the project

```bash
git clone https://github.com/YOUR-USERNAME/Margin-Console-Quick-Commerce-Analytics.git
```

### Step 2 – Install Python libraries

```bash
pip install pandas numpy matplotlib seaborn scipy scikit-learn openpyxl
```

### Step 3 – Explore the Python notebooks

Start with the data cleaning and EDA notebook, then proceed to statistical analysis, machine learning and pricing simulation.

### Step 4 – Run SQL in Databricks

Upload or access the dataset in your Databricks workspace, create a table or temporary view named `quick_commerce`, and execute the SQL scripts in the `databricks_sql` folder.

### Step 5 – Open the Power BI dashboard

Open the `.pbix` file and connect it to the exported analysis datasets if required.

---
## 10. Recommended Business Experiments [  [recommendation](https://docs.google.com/document/d/1gVXg_Byyd7G2JcwUhjPKD61ATJvl4vOqddtdcDvMwmQ/edit?usp=sharing)   ]

Based on the profitability analysis, the following business experiments are proposed to reduce order-level losses and improve contribution margins.

| Experiment | Proposed Change | Success Metric |
|---|---|---|
| Minimum Order Value | Test a ₹299 minimum order threshold against the existing baseline | Average profit per order |
| Distance-Based Delivery Fee | Test an additional ₹10–₹20 fee for longer-distance deliveries | Delivery cost recovery rate |
| Discount Optimisation | Replace blanket discounts with targeted customer and order-based discounts | Profit after discounts |
| Loss-Risk Identification | Flag orders with a predicted loss probability above 70% | Actual loss rate among flagged orders |
| City-Level Optimisation | Identify high-loss cities and investigate delivery cost, distance and discount patterns | City-level loss percentage |

### Expected Business Impact

1. **Improve profitability:** Reduce orders that generate negative contribution margins.
2. **Recover delivery costs:** Introduce distance-based pricing where operationally justified.
3. **Optimise promotional spending:** Focus discounts on orders where they can generate profitable outcomes.
4. **Enable proactive decisions:** Use risk scores to identify potentially loss-making orders.
5. **Improve regional performance:** Develop city-specific pricing and operational strategies.

### Experimentation Approach

These recommendations are proposed business experiments, not implemented or validated interventions.

Each experiment should be evaluated through an A/B test or controlled pilot, comparing results against a baseline before full-scale implementation.


---

** AI-Assisted Development.** 

I used ChatGPT, Claude and GitHub Copilot throughout the project for:
- Writing and improving SQL and Python code.
- Debugging errors and understanding technical concepts.
- Exploring analytical approaches and interpreting results.
- Improving project documentation and presentation.
** My contribution** : I reviewed, tested and validated the AI-assisted outputs and made the final analytical and business decisions.

---

# 👩‍💻  Author

**Bhuvaneshwari L.**

B.E. Electronics and Communication Engineering | 2026 Graduate

Interested in Data Analytics, Business Intelligence and solving real-world business problems using data.

**Skills demonstrated:** SQL, Databricks, Python, Statistics, Machine Learning, Power BI and Business Analysis.

---

⭐ If you find this project useful, feel free to explore the notebooks and SQL queries.
