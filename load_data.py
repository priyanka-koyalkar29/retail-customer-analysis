import pandas as pd

# Load dataset
df = pd.read_csv("data/OnlineRetail.csv")

# Basic checks
print("Dataset loaded successfully!")
print("Shape (rows, columns):", df.shape)

print("\nColumn names:")
print(df.columns)

print("\nFirst 5 rows:")
print(df.head())

print("\nMissing values per column:")
print(df.isnull().sum())

print("\nData types:")
print(df.dtypes)

print("\nBasic statistics:")
print(df.describe())

# Remove rows with missing CustomerID
df = df.dropna(subset=['CustomerID'])

# Remove negative quantities (returns)
df = df[df['Quantity'] > 0]

# Convert InvoiceDate to datetime
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# Create total price column
df['TotalPrice'] = df['Quantity'] * df['UnitPrice']


print("\nAfter cleaning:")
print("Shape:", df.shape)
print("\nMissing values:")
print(df.isnull().sum())
print("\nData types:")
print(df.dtypes)
print("\nFirst 5 rows:")
print(df.head())


df.to_csv("data/cleaned_retail_data.csv", index=False)
