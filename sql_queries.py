import matplotlib.pyplot as plt
import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("database/retail.db")

# Simple query to check table
query = "SELECT * FROM retail_sales LIMIT 5;"

df = pd.read_sql_query(query, conn)
print(df)


# Top 10 Customers by Revenue:
query = """
SELECT 
    CustomerID,
    SUM(TotalPrice) AS TotalRevenue
FROM retail_sales
GROUP BY CustomerID
ORDER BY TotalRevenue DESC
LIMIT 10;
"""

df = pd.read_sql_query(query, conn)
print("\nTop 10 Customers by Revenue:")
print(df)


# Country-wise Revenue:

query = """
SELECT 
    Country,
    SUM(TotalPrice) AS TotalRevenue
FROM retail_sales
GROUP BY Country
ORDER BY TotalRevenue DESC;
"""

df = pd.read_sql_query(query, conn)
print("\nCountry-wise Revenue:")
print(df)


# Monthly Sales Trend:

query = """
SELECT 
    strftime('%Y-%m', InvoiceDate) AS Month,
    SUM(TotalPrice) AS MonthlyRevenue
FROM retail_sales
GROUP BY Month
ORDER BY Month;
"""

df_monthly = pd.read_sql_query(query, conn)
print("\nMonthly Sales Trend:")
print(df_monthly)


# Visualization 1: Monthly Sales Trend (Line Chart)

plt.figure(figsize=(10, 5))
plt.plot(df_monthly['Month'], df_monthly['MonthlyRevenue'])
plt.xticks(rotation=45)
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.title("Monthly Revenue Trend")
plt.tight_layout()
plt.show()


# Top 10 Best-Selling Products:

query = """
SELECT 
    Description,
    SUM(Quantity) AS TotalQuantitySold
FROM retail_sales
GROUP BY Description
ORDER BY TotalQuantitySold DESC
LIMIT 10;
"""

df_best_products = pd.read_sql_query(query, conn)
print("\nTop 10 Best-Selling Products:")
print(df_best_products)

# Visualization 2: TOP 10 PRODUCTS (Bar Chart)

plt.figure(figsize=(10, 5))
plt.barh(df_best_products['Description'],
         df_best_products['TotalQuantitySold'])
plt.xlabel("Total Quantity Sold")
plt.ylabel("Product")
plt.title("Top 10 Best-Selling Products")
plt.gca().invert_yaxis()  # highest on top
plt.tight_layout()
plt.show()




conn.close()


