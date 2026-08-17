import pandas as pd
import matplotlib.pyplot as plt

# ============================================================
# COGNIFYZ TECHNOLOGIES - DATA ANALYSIS INTERNSHIP
# LEVEL 1 - TASK 3: PRICE RANGE DISTRIBUTION
# ============================================================

# ------------------------------------------------------------
# 1. Load Dataset
# ------------------------------------------------------------

file_path = "../Task_1_Top_Cuisines/Zomato_Dataset.csv"

df = pd.read_csv(file_path)

print("=" * 60)
print("PRICE RANGE DISTRIBUTION")
print("=" * 60)

print(f"Total restaurants: {len(df)}")

# ------------------------------------------------------------
# 2. Check Required Column
# ------------------------------------------------------------

if "Price_range" not in df.columns:
    raise ValueError("The 'Price_range' column was not found.")

# ------------------------------------------------------------
# 3. Clean Price Range Data
# ------------------------------------------------------------

price_range = pd.to_numeric(
    df["Price_range"],
    errors="coerce"
)

price_range = price_range.dropna()

# ------------------------------------------------------------
# 4. Calculate Distribution
# ------------------------------------------------------------

price_counts = price_range.value_counts().sort_index()

total_restaurants = price_counts.sum()

price_percentages = (
    price_counts / total_restaurants * 100
)

# ------------------------------------------------------------
# 5. Display Results
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("PRICE RANGE DISTRIBUTION")
print("=" * 60)

for price, count in price_counts.items():
    percentage = price_percentages[price]

    print(
        f"Price Range {int(price)}: "
        f"{count} restaurants "
        f"({percentage:.2f}%)"
    )

# ------------------------------------------------------------
# 6. Create Results DataFrame
# ------------------------------------------------------------

results = pd.DataFrame({
    "Price Range": price_counts.index.astype(int),
    "Restaurant Count": price_counts.values,
    "Percentage": price_percentages.values
})

print("\n" + "=" * 60)
print("RESULT TABLE")
print("=" * 60)

print(results.to_string(index=False))

# ------------------------------------------------------------
# 7. Save Results
# ------------------------------------------------------------

results.to_csv(
    "price_range_results.csv",
    index=False
)

# ------------------------------------------------------------
# 8. Create Bar Chart
# ------------------------------------------------------------

plt.figure(figsize=(9, 6))

bars = plt.bar(
    results["Price Range"].astype(str),
    results["Restaurant Count"]
)

plt.title("Distribution of Restaurants by Price Range")
plt.xlabel("Price Range")
plt.ylabel("Number of Restaurants")

# Add values above bars
for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        str(int(height)),
        ha="center",
        va="bottom"
    )

plt.tight_layout()

plt.savefig(
    "price_range_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ------------------------------------------------------------
# 9. Final Summary
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("TASK 3 COMPLETED")
print("=" * 60)

print("Price range distribution analyzed successfully.")
print("Percentages calculated successfully.")

print("\nFiles generated:")
print("- price_range_results.csv")
print("- price_range_distribution.png")