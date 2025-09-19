# 🚗 Car Sales Data Pipeline & Insights Dashboard

## 📌 Overview
This project builds an **end-to-end ETL pipeline** with Python + SQLite and a **Power BI Dashboard** to analyze second-hand car sales data.

- **ETL Pipeline (Python + Pandas + SQLite)**
  - Cleans and standardizes raw Kaggle car sales dataset
  - Validates anomalies (invalid price/year/brand)
  - Outputs both `.csv` and `.sqlite` database

- **Power BI Dashboard**
  - KPIs (Total records, Avg Price, Median Price, Invalid %)
  - Top 10 Car Models
  - Price Trend over Years
  - Market Share by Brand
  - Fuel Type Distribution
  - Anomaly Table (invalid records highlighted)

---

## 📂 Project Structure

car_sales_project/
│── data/
│ ├── raw/ # Original dataset
│ ├── clean/ # Cleaned dataset + SQLite DB
│
│── etl/
│ └── run_etl.py # ETL pipeline script
│
│── dashboard/
│ └── car_sales_dashboard.pbix # Power BI report
│
│── README.md
|── requirements.txt


---

## ⚙️ Setup Instructions

### 1️⃣ Clone repo
```bash
git clone https://github.com/YOUR_USERNAME/car-sales-etl-dashboard.git
cd car-sales-etl-dashboard
2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Run ETL
python etl/run_etl.py --infile "data/raw/car_sales_data.csv"


Outputs:

data/clean/car_sales.clean.csv

data/clean/car_sales.db

4️⃣ Open Dashboard

Open dashboard/car_sales_dashboard.pbix in Power BI Desktop

Refresh data connections if needed

📊 Dashboard Preview

![alt text](image.png)

🚀 Features

Automated ETL (clean + validate)

Interactive Power BI dashboard

KPI tracking

Outlier detection

📌 Dataset

Dataset from Kaggle – Mock Dataset of Second-Hand Car Sales

🙌 Author
Tanisha Chhimwal