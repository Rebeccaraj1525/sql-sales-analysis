# 🗄️ SQL Sales Analysis

A Data Analysis project combining MySQL and Python to query and 
visualise Superstore sales data. SQL queries extract insights 
directly from a MySQL database, which are then visualised using 
Python, Pandas, Matplotlib and Seaborn.

## 📌 Key Findings
- **Technology** is the highest selling category ($836,154)
- **West region** is the most profitable region ($108,419)
- **Canon imageCLASS 2200** is the top selling product (~$60,000)
- Sales show consistent **upward growth** from 2014 to 2017
- **Tables** is the biggest loss-making sub-category (-$17,000+)
- **Consumer segment** drives the highest sales ($1.16M)

## 📊 Charts Generated
- chart1_sales_by_category.png
- chart2_profit_by_region.png
- chart3_top_products.png
- chart4_monthly_trend.png
- chart5_segment_sales_profit.png
- chart6_loss_subcategories.png

## 🛠️ Tools Used
- MySQL 8.0, Python 3, Pandas, Matplotlib, Seaborn
- mysql-connector-python

## ▶️ How to Run
```bash
pip install pandas matplotlib seaborn mysql-connector-python
python import_data.py
python analysis.py
```

## 📂 Dataset
[Superstore Dataset on Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)