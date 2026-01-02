from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("database/retail.db")

# Create customer-level dataset
query = """
SELECT 
    CustomerID,
    COUNT(DISTINCT InvoiceNo) AS TotalOrders,
    SUM(TotalPrice) AS TotalSpent,
    AVG(TotalPrice) AS AvgOrderValue
FROM retail_sales
GROUP BY CustomerID;
"""

df = pd.read_sql_query(query, conn)


print(df.head())
conn.close()


# Select features for ML (ignore CustomerID)
features = df[['TotalOrders', 'TotalSpent', 'AvgOrderValue']]

# Scale the data
scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)


# Apply KMeans
kmeans = KMeans(n_clusters=3, random_state=42)
df['Cluster'] = kmeans.fit_predict(scaled_features)

print("\nCustomer Segments:")
print(df.head())
