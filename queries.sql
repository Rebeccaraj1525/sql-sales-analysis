-- ── Use the database ──────────────────────────────
USE superstore_db;

-- ── Query 1: Total Sales by Category ─────────────
SELECT Category, 
       ROUND(SUM(Sales), 2) AS Total_Sales
FROM sales
GROUP BY Category
ORDER BY Total_Sales DESC;

-- ── Query 2: Total Profit by Region ──────────────
SELECT Region, 
       ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY Region
ORDER BY Total_Profit DESC;

-- ── Query 3: Top 10 Best Selling Products ────────
SELECT Product_Name, 
       ROUND(SUM(Sales), 2) AS Total_Sales
FROM sales
GROUP BY Product_Name
ORDER BY Total_Sales DESC
LIMIT 10;

-- ── Query 4: Monthly Sales Trend ─────────────────
SELECT DATE_FORMAT(STR_TO_DATE(Order_Date, '%m/%d/%Y'), '%Y-%m') AS Month,
       ROUND(SUM(Sales), 2) AS Monthly_Sales
FROM sales
GROUP BY Month
ORDER BY Month;

-- ── Query 5: Segment wise Sales and Profit ───────
SELECT Segment,
       ROUND(SUM(Sales), 2) AS Total_Sales,
       ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY Segment
ORDER BY Total_Sales DESC;

-- ── Query 6: Bottom 5 Loss Making Sub Categories ─
SELECT Sub_Category,
       ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY Sub_Category
ORDER BY Total_Profit ASC
LIMIT 5;