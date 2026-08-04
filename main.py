"""
Exercise: Clean and Visualize
Module 2 — Advanced Python & Data Handling
Estimated time: 45 minutes

Objective: Clean a messy DataFrame using pandas, then create and save
at least 2 charts using matplotlib.
"""

import os

import matplotlib
matplotlib.use("Agg")  # Save charts without opening a display window

import matplotlib.pyplot as plt
import pandas as pd


# ============================================================
# Input data — do not modify this
# ============================================================

messy = pd.DataFrame({
    "product": [
        "Widget A",
        "Widget B",
        "widget a",
        "Widget C",
        "Widget B",
        "Widget A",
        " Widget C",
        "Widget D",
        None,
        "Widget A",
    ],
    "sales": [
        "150",
        "200",
        "175",
        "300",
        "200",
        "180",
        "250",
        "abc",
        "100",
        "-50",
    ],
    "date": [
        "2025-01-01",
        "2025-01-01",
        "2025-01-02",
        "2025-01-02",
        "2025-01-03",
        "2025-01-03",
        "2025-01-04",
        "2025-01-04",
        "2025-01-05",
        "2025-01-05",
    ],
    "region": [
        "North",
        "South",
        "north",
        "East",
        "South",
        "West",
        "east",
        "North",
        "South",
        "West",
    ],
})

print("=" * 60)
print("BEFORE CLEANING")
print("=" * 60)
print(f"Shape: {messy.shape}")
print(messy.to_string(index=False))


# ============================================================
# TASK 1 — CLEAN the data
# Work on a copy so the original `messy` is preserved.
# ============================================================

df = messy.copy()

# Step 1: Remove rows where product is missing.
df = df.dropna(subset=["product"])

# Step 2: Standardize product names.
df["product"] = df["product"].str.strip().str.title()

# Step 3: Standardize region names.
df["region"] = df["region"].str.strip().str.title()

# Step 4: Convert sales to numeric.
# Invalid values such as "abc" become NaN.
df["sales"] = pd.to_numeric(df["sales"], errors="coerce")

# Remove rows whose sales value could not be converted.
df = df.dropna(subset=["sales"])

# Step 5: Remove negative sales values.
df = df[df["sales"] >= 0]

# Step 6: Remove exact duplicate rows.
df = df.drop_duplicates()

# Step 7: Convert dates to datetime values.
df["date"] = pd.to_datetime(df["date"])

# Reset the row numbers after removing records.
df = df.reset_index(drop=True)


print("\n" + "=" * 60)
print("AFTER CLEANING")
print("=" * 60)
print(f"Shape: {df.shape}")
print(df.to_string(index=False))


# ============================================================
# TASK 2 — ANALYZE the cleaned data
# ============================================================

total_by_product = (
    df.groupby("product")["sales"]
    .sum()
    .sort_values(ascending=False)
)

daily_sales = (
    df.groupby("date")["sales"]
    .sum()
    .sort_index()
)

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)

print("\nTotal sales by product:")
print(total_by_product.to_string())

print("\nDaily sales:")
print(daily_sales.to_string())

print("\nSales statistics:")
print(df["sales"].describe().round(2).to_string())


# ============================================================
# TASK 3 — VISUALIZE
# ============================================================

fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle(
    "Widget Sales Analysis",
    fontsize=14,
    fontweight="bold",
)

# Chart 1: Bar chart — total sales by product
axes[0].bar(
    total_by_product.index,
    total_by_product.values,
)

axes[0].set_title("Total Sales by Product")
axes[0].set_xlabel("Product")
axes[0].set_ylabel("Total Sales")
axes[0].tick_params(axis="x", rotation=45)

# Chart 2: Line chart — daily sales trend
axes[1].plot(
    daily_sales.index,
    daily_sales.values,
    marker="o",
)

axes[1].set_title("Daily Sales Trend")
axes[1].set_xlabel("Date")
axes[1].set_ylabel("Total Sales")
axes[1].tick_params(axis="x", rotation=45)
axes[1].grid(True)

# Chart 3: Histogram — sales distribution
axes[2].hist(
    df["sales"],
    bins=5,
    edgecolor="black",
)

axes[2].set_title("Sales Distribution")
axes[2].set_xlabel("Sales Amount")
axes[2].set_ylabel("Frequency")

plt.tight_layout(rect=[0, 0, 1, 0.93])


# ============================================================
# TASK 4 — SAVE the chart
# ============================================================

output_dir = os.path.join(
    os.path.dirname(__file__),
    "output",
)

os.makedirs(output_dir, exist_ok=True)

output_path = os.path.join(
    output_dir,
    "charts.png",
)

plt.savefig(
    output_path,
    dpi=120,
    bbox_inches="tight",
)

plt.close()

print("\n" + "=" * 60)
print(f"Charts saved to: {output_path}")
print("=" * 60)