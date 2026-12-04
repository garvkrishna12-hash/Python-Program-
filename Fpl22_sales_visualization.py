import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read the number of records
n = int(input("Enter number of records: "))

# Read n labelled sales records
records = []
for _ in range(n):
    label, sales = input().split()
    records.append({
        "Label": label,
        "Sales": float(sales)
    })

# Store records in a Pandas DataFrame (preserves input order)
df = pd.DataFrame(records)

# 1. Create and save Matplotlib line chart
plt.figure(figsize=(8, 5))
plt.plot(df["Label"], df["Sales"], marker="o", linestyle="-", color="royalblue")
plt.title("Sales Trend by Label")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# 2. Create and save Seaborn bar chart
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Label", y="Sales", hue="Label", palette="viridis", legend=False)
plt.title("Sales Comparison by Label")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

# Calculate total sales and highest sales label (idxmax picks the first record on ties)
total_sales = df["Sales"].sum()
highest_idx = df["Sales"].idxmax()
highest_label = df.loc[highest_idx, "Label"]
highest_sales = df.loc[highest_idx, "Sales"]

# Display results with two decimal places
print(f"Total Sales: {total_sales:.2f}")
print(f"Highest Sales Label: {highest_label} ({highest_sales:.2f})")
