import pandas as pd
import sqlite3

# Load cleaned data
df = pd.read_csv("data/cleaned_retail_data.csv")

# Connect to SQLite database (it will be created)
conn = sqlite3.connect("database/retail.db")

# Store dataframe as SQL table
df.to_sql("retail_sales", conn, if_exists="replace", index=False)

print("Data successfully loaded into SQL database!")

# Close connection
conn.close()
