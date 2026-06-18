# Mutual Fund Analytics Platform

## Bluestock Fintech Data Analyst Internship Project

---

# Project Overview

The Mutual Fund Analytics Platform is an end-to-end data analytics project developed as part of the Bluestock Fintech Data Analyst Internship.

The project focuses on analyzing mutual fund data to generate meaningful financial insights related to fund performance, NAV trends, Asset Under Management (AUM), risk metrics, and investor transaction behavior.

Raw mutual fund datasets are processed, cleaned, stored in a structured SQLite database, analyzed using SQL and Python, and finally visualized through an interactive Streamlit dashboard.

The platform helps users understand mutual fund performance, compare investment options, and analyze investor activity patterns through data-driven insights.

---

# Project Objectives

The main objectives of this project are:

- Analyze mutual fund performance and historical returns
- Compare funds using return and risk parameters
- Track NAV movement over time
- Analyze Asset Under Management (AUM) distribution
- Study investor transaction behavior
- Create an interactive financial analytics dashboard
- Apply data analytics techniques on financial datasets

---

# Technology Stack

## Programming Language

- Python

## Database

- SQLite

## Data Processing

- Pandas
- NumPy

## Data Visualization

- Plotly
- Streamlit Charts

## Dashboard Development

- Streamlit

## SQL

- SQLite Analytical Queries

## Development Environment

- Jupyter Notebook
- VS Code

---

# Project Workflow

The project follows the complete data analytics lifecycle:

1. Data Collection
2. Data Cleaning
3. Data Transformation
4. Database Design
5. SQL Analysis
6. Dashboard Development
7. Financial Insights Generation

---

# Project Structure

```
BLUESTOCK_MF_CAPSTONE
│
├── dashboard
│   └── app.py
│
├── data
│   ├── raw
│   ├── processed
│   └── db
│       └── bluestock_mf.db
│
├── notebooks
│   ├── 01_data_ingestion.ipynb
│   ├── 02_data_cleaning.ipynb
│   └── mutual_fund_analysis.ipynb
│
├── scripts
│   ├── data_ingestion.py
│   ├── load_database.py
│   ├── check_database.py
│   └── run_queries.py
│
├── sql
│   ├── schema.sql
│   └── queries.sql
│
├── reports
│   └── data_quality_report.md
│
├── requirements.txt
│
└── README.md
```

# Database Design

The project uses a SQLite database with a structured analytical schema.

## Database Tables

---

## 1. dim_fund

Contains mutual fund master information.

Includes:

- Fund house
- Scheme name
- Category
- Sub-category
- Plan type
- Fund manager
- Risk category
- Expense ratio
- Investment details

---

## 2. fact_performance

Contains mutual fund performance metrics.

Includes:

- 1 Year Return
- 3 Year Return
- 5 Year Return
- Benchmark Return
- Alpha
- Beta
- Sharpe Ratio
- Sortino Ratio
- Standard Deviation
- Maximum Drawdown
- Risk Grade

---

## 3. fact_nav

Contains historical NAV information.

Includes:

- NAV date
- NAV value
- Fund identifier

Used for:

- NAV trend analysis
- Fund movement visualization

---

## 4. fact_aum

Contains Asset Under Management details.

Includes:

- Fund house
- AUM value
- Number of schemes
- Date-wise AUM tracking

---

## 5. fact_transactions

Contains investor transaction information.

Includes:

- Transaction type
- Investment amount
- Location
- Investor demographics
- Payment mode
- KYC status

---

# Dashboard Features

The Streamlit dashboard provides interactive financial analytics.

---

# 1. Database Overview

Displays:

- Total Mutual Funds
- NAV Records
- Performance Records
- AUM Records
- Transaction Records

---

# 2. Performance Analytics

Provides insights on:

- Top performing mutual funds
- Highest 5-year returns
- Category-wise performance comparison

Visualization:

- Bar charts
- Performance ranking

---

# 3. Risk and Return Analysis

Analyzes:

- Return metrics
- Risk grades
- Sharpe Ratio
- Alpha
- Beta

Helps compare funds based on risk-adjusted performance.

---

# 4. AUM Analytics

Provides:

- Fund house ranking
- Total AUM distribution
- Largest AMC identification

Visualization:

- AUM comparison charts

---

# 5. NAV Trend Analysis

Allows users to:

- Select mutual funds
- Track NAV movement
- Analyze historical NAV trends

Visualization:

- Interactive line charts

---

# 6. Investor Transaction Analytics

Analyzes:

- Transaction volume
- Investment activity
- Transaction type distribution
- Investor behavior patterns

---

# SQL Analysis Performed

The project includes analytical SQL queries such as:

- Total number of mutual funds
- Top performing funds by returns
- Average returns by category
- Total AUM by fund house
- Transaction volume analysis

---

# Key Insights Generated

Some example insights from the analysis:

- Small cap funds showed strong historical return performance
- Large fund houses managed higher AUM values
- Mutual funds displayed different risk-return characteristics
- Investor transaction activity varied across categories
- Performance metrics help compare investment opportunities

---

# How to Run the Project

## Step 1: Clone or Download Project

Open project folder in VS Code.

---

## Step 2: Create Virtual Environment
python -m venv venv

---

## Step 3: Activate Virtual Environment

Windows:
venv\Scripts\activate

---

## Step 4: Install Dependencies
pip install -r requirements.txt

---

## Step 5: Run Database Queries
python scripts/run_queries.py

---

## Step 6: Launch Streamlit Dashboard
streamlit run dashboard/app.py

---

# Skills Demonstrated

This project demonstrates:

- Data Cleaning
- Data Analysis
- SQL Query Writing
- Database Management
- Financial Analytics
- Dashboard Development
- Data Visualization
- Business Insight Generation

---

# Future Improvements

Possible enhancements:

- Add live NAV API integration
- Add mutual fund recommendation system
- Add portfolio optimization module
- Deploy dashboard online
- Add machine learning based return prediction

---

# Conclusion

The Mutual Fund Analytics Platform demonstrates how financial datasets can be transformed into meaningful business insights using analytics tools.

The project combines Python, SQL, SQLite, and Streamlit to build a complete financial analytics solution suitable for investment analysis and decision support.

---

# Author

Data Analyst Intern

Bluestock Fintech Internship
