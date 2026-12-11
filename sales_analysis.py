import pandas as pd
import matplotlib.pyplot as plt

# Load dataset

df = pd.read_csv("cleaned_dataset.csv")

print("SALES DATASET")
print(df.head())

print("\nDATASET INFORMATION")
print(df.info())

# STEP 2: Calculate Total Sales

df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

total_sales = df["Total_Sales"].sum()

print("\nTOTAL SALES ANALYSIS")

print("Total Sales Revenue: Rs.", total_sales)

print("\nFIRST 10 SALES RECORDS")

print(df[["Product", "Quantity", "Unit_Price", "Total_Sales"]].head(10))

# STEP 3: Calculate Average Order Value

average_order_value = (
    df.groupby("Order_ID")["Total_Sales"].sum().mean()
)

print("\nAVERAGE ORDER VALUE")

print("Average Order Value: Rs.", round(average_order_value, 2))

# STEP 4: Top 5 Best-Selling Products

top_products = df.groupby("Product")["Quantity"].sum()

top_products = top_products.sort_values(
    ascending=False
)

print("\nTOP 5 BEST-SELLING PRODUCTS")

print(top_products.head(5))

# STEP 5: Category-wise Sales

category_sales = df.groupby("Category")["Total_Sales"].sum()

category_sales = category_sales.sort_values(
    ascending=False
)

print("\nCATEGORY-WISE SALES")

print(category_sales)

# STEP 6: Region-wise Sales

region_sales = df.groupby("Region")["Total_Sales"].sum()

region_sales = region_sales.sort_values(
    ascending=False
)

print("\nREGION-WISE SALES")

print(region_sales)

# STEP 7: Monthly Sales Analysis

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

df["Month"] = df["Order_Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Total_Sales"].sum()

print("\nMONTHLY SALES ANALYSIS")

print(monthly_sales)

# CHART 1: Category-wise Sales

category_sales.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Revenue")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/category_sales.png")

plt.show()

# CHART 2: Region-wise Sales

region_sales.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Sales Distribution by Region")

plt.ylabel("")

plt.tight_layout()

plt.savefig("charts/region_sales.png")

plt.show()

# CHART 3: Top 5 Products

top_products.head(5).plot(kind="bar")

plt.title("Top 5 Best-Selling Products")

plt.xlabel("Product")
plt.ylabel("Quantity Sold")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/top_products.png")

plt.show()

# CHART 4: Monthly Sales Trend

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")

plt.xlabel("Month")
plt.ylabel("Revenue")

plt.xticks(rotation=45)

plt.grid(True)

plt.tight_layout()

plt.savefig("charts/monthly_sales.png")

plt.show()