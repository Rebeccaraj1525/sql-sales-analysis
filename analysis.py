import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import mysql.connector

# ── Connect to MySQL ──────────────────────────────
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="superstore_db"
)

print("✅ Connected to MySQL successfully!")

# ── Query 1: Sales by Category ────────────────────
q1 = pd.read_sql("""
    SELECT Category, ROUND(SUM(Sales), 2) AS Total_Sales
    FROM sales
    GROUP BY Category
    ORDER BY Total_Sales DESC
""", conn)

plt.figure(figsize=(8, 5))
sns.barplot(x="Category", y="Total_Sales", data=q1,
            palette=["#1F3864", "#2E75B6", "#4CAF50"])
plt.title("Total Sales by Category", fontsize=16, fontweight="bold")
plt.xlabel("Category", fontsize=13)
plt.ylabel("Total Sales ($)", fontsize=13)
for i, val in enumerate(q1["Total_Sales"]):
    plt.text(i, val + 1000, f"${val:,.0f}", ha="center",
             fontsize=11, fontweight="bold")
plt.tight_layout()
plt.savefig("chart1_sales_by_category.png", dpi=150)
plt.show()
print("Chart 1 done ✅")

# ── Query 2: Profit by Region ─────────────────────
q2 = pd.read_sql("""
    SELECT Region, ROUND(SUM(Profit), 2) AS Total_Profit
    FROM sales
    GROUP BY Region
    ORDER BY Total_Profit DESC
""", conn)

plt.figure(figsize=(8, 5))
colors = ["#4CAF50" if p > 0 else "#FF7043" for p in q2["Total_Profit"]]
sns.barplot(x="Region", y="Total_Profit", data=q2, palette=colors)
plt.title("Total Profit by Region", fontsize=16, fontweight="bold")
plt.xlabel("Region", fontsize=13)
plt.ylabel("Total Profit ($)", fontsize=13)
for i, val in enumerate(q2["Total_Profit"]):
    plt.text(i, val + 500, f"${val:,.0f}", ha="center",
             fontsize=11, fontweight="bold")
plt.tight_layout()
plt.savefig("chart2_profit_by_region.png", dpi=150)
plt.show()
print("Chart 2 done ✅")

# ── Query 3: Top 10 Products ──────────────────────
q3 = pd.read_sql("""
    SELECT Product_Name, ROUND(SUM(Sales), 2) AS Total_Sales
    FROM sales
    GROUP BY Product_Name
    ORDER BY Total_Sales DESC
    LIMIT 10
""", conn)

plt.figure(figsize=(12, 6))
sns.barplot(x="Total_Sales", y="Product_Name", data=q3, palette="Blues_r")
plt.title("Top 10 Best Selling Products", fontsize=16, fontweight="bold")
plt.xlabel("Total Sales ($)", fontsize=13)
plt.ylabel("Product", fontsize=13)
plt.tight_layout()
plt.savefig("chart3_top_products.png", dpi=150)
plt.show()
print("Chart 3 done ✅")

# ── Query 4: Monthly Sales Trend ──────────────────
q4 = pd.read_sql("""
    SELECT DATE_FORMAT(STR_TO_DATE(Order_Date, '%m/%d/%Y'), '%Y-%m') AS Month,
           ROUND(SUM(Sales), 2) AS Monthly_Sales
    FROM sales
    GROUP BY Month
    ORDER BY Month
""", conn)

plt.figure(figsize=(14, 5))
plt.plot(q4["Month"], q4["Monthly_Sales"],
         color="#1F3864", linewidth=2, marker="o", markersize=4)
plt.title("Monthly Sales Trend", fontsize=16, fontweight="bold")
plt.xlabel("Month", fontsize=13)
plt.ylabel("Total Sales ($)", fontsize=13)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("chart4_monthly_trend.png", dpi=150)
plt.show()
print("Chart 4 done ✅")

# ── Query 5: Segment wise Sales ───────────────────
q5 = pd.read_sql("""
    SELECT Segment,
           ROUND(SUM(Sales), 2) AS Total_Sales,
           ROUND(SUM(Profit), 2) AS Total_Profit
    FROM sales
    GROUP BY Segment
    ORDER BY Total_Sales DESC
""", conn)

x = range(len(q5["Segment"]))
width = 0.35
plt.figure(figsize=(9, 5))
plt.bar([i - width/2 for i in x], q5["Total_Sales"],
        width, label="Sales", color="#1F3864")
plt.bar([i + width/2 for i in x], q5["Total_Profit"],
        width, label="Profit", color="#4CAF50")
plt.xticks(list(x), q5["Segment"])
plt.title("Sales vs Profit by Segment", fontsize=16, fontweight="bold")
plt.xlabel("Segment", fontsize=13)
plt.ylabel("Amount ($)", fontsize=13)
plt.legend()
plt.tight_layout()
plt.savefig("chart5_segment_sales_profit.png", dpi=150)
plt.show()
print("Chart 5 done ✅")

# ── Query 6: Loss Making Sub-Categories ───────────
q6 = pd.read_sql("""
    SELECT Sub_Category, ROUND(SUM(Profit), 2) AS Total_Profit
    FROM sales
    GROUP BY Sub_Category
    ORDER BY Total_Profit ASC
    LIMIT 5
""", conn)

plt.figure(figsize=(9, 5))
sns.barplot(x="Total_Profit", y="Sub_Category", data=q6, palette="Reds_r")
plt.title("Bottom 5 Loss Making Sub-Categories", fontsize=16, fontweight="bold")
plt.xlabel("Total Profit ($)", fontsize=13)
plt.ylabel("Sub-Category", fontsize=13)
plt.tight_layout()
plt.savefig("chart6_loss_subcategories.png", dpi=150)
plt.show()
print("Chart 6 done ✅")

conn.close()
print("\n🎉 All 6 charts saved successfully!")