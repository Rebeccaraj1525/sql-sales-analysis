import pandas as pd
import mysql.connector

# ── Load CSV ──────────────────────────────────────
df = pd.read_csv(r"C:\Users\user\OneDrive\Documents\GitHub\sales-analysis-dashboard\Sample - Superstore.csv", 
                 encoding="latin1")

# ── Clean column names ────────────────────────────
df.columns = df.columns.str.strip().str.replace(" ", "_").str.replace("-", "_")
print("Columns:", df.columns.tolist())
print("Shape:", df.shape)

# ── Connect to MySQL ──────────────────────────────
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="superstore_db"
)
cursor = conn.cursor()

# ── Drop and recreate table ───────────────────────
cursor.execute("DROP TABLE IF EXISTS sales")
cursor.execute("""
    CREATE TABLE sales (
        Row_ID INT,
        Order_ID VARCHAR(50),
        Order_Date VARCHAR(50),
        Ship_Date VARCHAR(50),
        Ship_Mode VARCHAR(50),
        Customer_ID VARCHAR(50),
        Customer_Name VARCHAR(100),
        Segment VARCHAR(50),
        Country VARCHAR(50),
        City VARCHAR(50),
        State VARCHAR(50),
        Postal_Code VARCHAR(20),
        Region VARCHAR(50),
        Product_ID VARCHAR(50),
        Category VARCHAR(50),
        Sub_Category VARCHAR(50),
        Product_Name VARCHAR(255),
        Sales DECIMAL(10,2),
        Quantity INT,
        Discount DECIMAL(5,2),
        Profit DECIMAL(10,2)
    )
""")

# ── Insert rows ───────────────────────────────────
inserted = 0
for _, row in df.iterrows():
    try:
        cursor.execute("""
            INSERT INTO sales (Row_ID, Order_ID, Order_Date, Ship_Date,
            Ship_Mode, Customer_ID, Customer_Name, Segment, Country,
            City, State, Postal_Code, Region, Product_ID, Category,
            Sub_Category, Product_Name, Sales, Quantity, Discount, Profit)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """, tuple(row[:21]))
        inserted += 1
    except Exception as e:
        print(f"Skipped row: {e}")

conn.commit()
cursor.close()
conn.close()

print(f"\n✅ Import complete! {inserted} rows inserted into MySQL.")