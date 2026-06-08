# 🏦 Banking Domain Analysis

> A comprehensive Exploratory Data Analysis (EDA) project on banking customer data using Python, Pandas, Matplotlib, Seaborn, and Power BI to uncover customer behavior, financial trends, and business insights.

---

## 📌 Project Overview

Banks generate massive amounts of customer and financial data every day. Extracting meaningful insights from this data is essential for understanding customer behavior, managing risk, improving services, and supporting strategic business decisions.

This project analyzes a banking dataset containing **3,000 customer records** and **25 banking-related attributes** to identify patterns in income, savings, loans, deposits, customer loyalty, and risk factors.

The project combines **Python-based data analysis** with an **interactive Power BI dashboard** for business reporting and visualization.

---

## 🎯 Objectives

The main objectives of this project are:

- Analyze customer demographics and financial profiles.
- Segment customers based on income levels.
- Study banking product usage patterns.
- Identify relationships between loans, deposits, savings, and income.
- Understand customer loyalty behavior.
- Evaluate risk-related factors.
- Generate actionable business insights through data visualization.

---

## 📂 Repository Structure

```text
Banking-Domain-Analysis/
│
├── Banking.csv
├── banking.py
├── Banking Dashboard (2025).pbix
└── README.md
```

---

## 📊 Dataset Information

### Dataset Summary

| Metric | Value |
|----------|----------|
| Total Records | 3000 |
| Total Features | 25 |
| Domain | Banking |
| Dataset Type | Customer Financial Data |

### Key Features

| Feature | Description |
|----------|-------------|
| Client ID | Unique customer identifier |
| Name | Customer name |
| Age | Customer age |
| Nationality | Customer nationality |
| Occupation | Customer profession |
| Estimated Income | Annual estimated income |
| Loyalty Classification | Customer loyalty category |
| Credit Card Balance | Outstanding credit card balance |
| Bank Loans | Loan amount |
| Bank Deposits | Deposit amount |
| Checking Accounts | Checking account balance |
| Saving Accounts | Savings account balance |
| Foreign Currency Account | Foreign currency holdings |
| Business Lending | Business loan amount |
| Properties Owned | Number of properties owned |
| Risk Weighting | Risk assessment category |

---

# 🛠️ Technologies Used

## Programming Language

- Python

## Python Libraries

- Pandas
- NumPy
- Matplotlib
- Seaborn

## Business Intelligence Tool

- Power BI

---

# 🔍 Exploratory Data Analysis

## 1. Data Understanding

The project begins with understanding the dataset structure.

### Activities Performed

- Dataset inspection
- Shape analysis
- Data type identification
- Statistical summary generation
- Missing value verification

### Functions Used

```python
df.head()
df.info()
df.describe()
```

---

## 2. Income Band Segmentation

Customers are categorized into income groups to simplify financial analysis.

### Income Categories

| Income Band | Income Range |
|------------|-------------|
| Low Income | Less than 100,000 |
| Medium Income | 100,000 – 300,000 |
| High Income | Greater than 300,000 |

### Business Purpose

- Identify premium customers
- Understand income distribution
- Support customer segmentation strategies

---

## 3. Categorical Data Analysis

The project analyzes categorical variables to understand customer distribution.

### Variables Analyzed

- Nationality
- Occupation
- Fee Structure
- Loyalty Classification
- Risk Weighting
- Properties Owned
- Amount of Credit Cards
- Gender
- Income Band

### Visualizations

- Count Plots
- Frequency Charts
- Distribution Analysis

### Insights

- Most common customer occupations
- Loyalty category distribution
- Credit card ownership trends
- Risk classification patterns

---

## 4. Numerical Data Analysis

Financial and demographic variables are analyzed using distribution plots.

### Variables Analyzed

- Age
- Estimated Income
- Superannuation Savings
- Credit Card Balance
- Bank Loans
- Bank Deposits
- Checking Accounts
- Saving Accounts
- Foreign Currency Account
- Business Lending

### Techniques Used

- Histograms
- Distribution Curves
- KDE Plots

### Purpose

- Understand data spread
- Detect skewness
- Identify concentration patterns

---

## 5. Correlation Analysis

A correlation matrix is generated to study relationships between financial variables.

### Variables Included

- Age
- Income
- Savings
- Deposits
- Loans
- Credit Card Balance
- Business Lending
- Foreign Currency Account

### Visualization

- Correlation Heatmap

### Business Benefits

- Understand financial dependencies
- Identify customer behavior trends
- Support strategic decision-making

---

## 6. Regression Analysis

Regression plots are used to identify relationships between major banking indicators.

### Relationships Studied

| Independent Variable | Dependent Variable |
|----------------------|-------------------|
| Bank Deposits | Saving Accounts |
| Checking Accounts | Saving Accounts |
| Checking Accounts | Foreign Currency Account |
| Age | Superannuation Savings |
| Estimated Income | Checking Accounts |
| Bank Loans | Credit Card Balance |
| Business Lending | Bank Loans |

### Objective

Identify positive or negative trends that can help explain customer financial behavior.

---

# 📈 Power BI Dashboard

The project includes a Power BI dashboard for interactive reporting.

### Dashboard File

```text
Banking Dashboard (2025).pbix
```

### Dashboard Features

- Customer Segmentation
- Income Analysis
- Deposit Analysis
- Loan Analysis
- Customer Loyalty Insights
- Risk Assessment
- Banking Product Usage
- Interactive Filters

---

# 💡 Key Insights

### Customer Income Patterns

Higher-income customers generally maintain larger account balances and participate more actively in banking products.

### Savings and Deposits

Savings accounts show a strong positive relationship with bank deposits.

### Lending Behavior

Customers with larger credit card balances often have higher loan exposure.

### Retirement Savings

Superannuation savings tend to increase with age.

### Business Lending

Business lending is closely associated with total loan exposure.

### Risk Assessment

Risk-weighting categories provide valuable information for customer profiling and risk management.

---


# 📚 Skills Demonstrated

This project showcases practical skills in:

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Statistical Analysis
- Data Visualization
- Business Analytics
- Banking Domain Analysis
- Power BI Dashboard Development
- Insight Generation
- Python Programming

---

# 🔮 Future Enhancements

- Customer Segmentation using Machine Learning
- Loan Default Prediction
- Customer Churn Analysis
- Fraud Detection Models
- Credit Risk Prediction
- Streamlit Dashboard Deployment
- Automated Report Generation

---


### Technical Skills

- Python
- SQL
- Power BI
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Data Analytics
- Machine Learning

---

