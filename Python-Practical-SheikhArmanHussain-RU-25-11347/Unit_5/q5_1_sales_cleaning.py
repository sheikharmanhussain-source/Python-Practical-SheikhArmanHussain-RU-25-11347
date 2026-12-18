import pandas as pd
import numpy as np

data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 102, 105],
    "Date": pd.date_range("2026-01-01", periods=15).tolist() + [pd.Timestamp("2026-01-02"), pd.Timestamp("2026-01-05")],
    "Region": ["North", "South", "East", "West", np.nan, "North", "South", "East", "West", "North", "South", "East", "West", "North", "South", "South", np.nan],
    "Category": ["Tech", "Office", "Tech", "Furniture", "Office", "Tech", "Furniture", "Office", "Tech", "Office", "Tech", "Furniture", "Office", "Tech", "Furniture", "Office", "Office"],
    "Product": ["Laptop", "Paper", "Mouse", "Chair", "Pen", "Keyboard", "Desk", "Stapler", "Monitor", "Binder", "Webcam", "Lamp", "Marker", "Tablet", "Shelf", "Paper", "Pen"],
    "Units_Sold": [2, 10, np.nan, 4, 20, 5, 2, 8, 3, 12, np.nan, 6, 15, 1, 3, 10, 20],
    "Unit_Price": [50000, 300, 800, 4500, 50, 1200, 8000, 250, 12000, 150, 2000, 1500, 100, 25000, 3500, 300, 50],
}

df = pd.DataFrame(data)
df = df.drop_duplicates()

df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("Cleaned Data Sample (iloc):")
print(df.iloc[:5])

print("\nHigh Value Orders (loc):")
print(df.loc[df["Total_Sales"] > 10000, ["Order_ID", "Region", "Product", "Total_Sales"]])

print("\nSummary by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\nSummary by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\nDescriptive Statistics:")
print(df.describe())
