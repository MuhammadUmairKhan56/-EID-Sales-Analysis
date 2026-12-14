"""
Eid Sales Analysis – Pakistan (adapted demonstration dataset)
Prepared by Muhammad Umair Khan

Place Eid_Sales_Data_Pakistan.csv in the same directory before running.
The input is an adaptation of an Indian Diwali sample dataset. Pakistani
customer names and city/zone labels are illustrative; the currency and
locations are not verified as real Pakistani transaction data.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid", palette="deep")
DATA_FILE = Path("Eid_Sales_Data_Pakistan.csv")
if not DATA_FILE.exists():
    raise FileNotFoundError("Place Eid_Sales_Data_Pakistan.csv beside this script.")

df = pd.read_csv(DATA_FILE)
df.columns = df.columns.str.strip()
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].astype("string").str.strip()

for col in ["Age", "Orders", "Sales_Amount"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df = df.dropna(subset=["Age", "Orders", "Sales_Amount"]).drop_duplicates().copy()
df[["Age", "Orders", "Sales_Amount"]] = df[["Age", "Orders", "Sales_Amount"]].astype("int64")

print("Dataset shape:", df.shape)
print("Total sales (source dataset units):", f'{df["Sales_Amount"].sum():,}')
print("Total orders:", f'{df["Orders"].sum():,}')
print("Unique customers:", df["Customer_ID"].nunique())

def plot_top(group_col, title, top_n=10):
    result = (df.groupby(group_col, as_index=False)["Sales_Amount"]
                .sum().sort_values("Sales_Amount", ascending=False).head(top_n))
    plt.figure(figsize=(11, 5))
    sns.barplot(data=result, x="Sales_Amount", y=group_col, color="#3B82A0")
    plt.title(title)
    plt.xlabel("Sales Amount (source dataset units)")
    plt.ylabel(group_col.replace("_", " "))
    plt.tight_layout()
    plt.show()
    return result

print("\nTop cities:")
print(plot_top("City", "Top Cities by Sales Amount").to_string(index=False))
print("\nTop product categories:")
print(plot_top("Product_Category", "Top Product Categories by Sales Amount").to_string(index=False))
print("\nTop occupations:")
print(plot_top("Occupation", "Top Occupations by Sales Amount").to_string(index=False))

print("\nPortfolio: https://muhammadumairkhan56.github.io")
print("GitHub: https://github.com/MuhammadUmairKhan56")
print("LinkedIn: https://www.linkedin.com/in/muhammad-umair-khan-66091044a/")
