import pandas as pd
import matplotlib.pyplot as plt

# loading the data
df = pd.read_csv("data/sales_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

#Quick look at what we're working with
print("First few rows:")
print(df.head())
print(f"\nWe have {len(df)} records in total")

#fixing dates and then creating month column
df["Month"] = df["Date"].dt.to_period("M")
monthly_sales = df.groupby("Month")["Sales"].sum()
cat_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)

# Data quality - always good to check
print("\nQuick data check:")
print(f"Missing values: {df.isnull().sum().sum()}")
print(f"Duplicates: {df.duplicated().sum()}")
print(f"Sales range: R{df['Sales'].min():,} - R{df['Sales'].max():,}")

# ---- Chart 1: Daily sales with moving average ----
plt.figure(figsize=(12, 6))
plt.plot(df["Date"], df["Sales"], marker='o', linewidth=1.5, alpha=0.6, label='Daily Sales')

#m moving average to smooth things out
df['MA7'] = df['Sales'].rolling(window=7).mean()
plt.plot(df['Date'], df['MA7'], 'r-', linewidth=2.5, label='7-Day Average')

plt.title("Daily Sales with Moving Average", fontsize=14)
plt.xlabel("Date")
plt.ylabel("Sales (R)")
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("charts/sales_trend_with_moving_avg.png", dpi=300)
plt.show()

# Monthly trend with annotation 
plt.figure(figsize=(10, 6))
plt.plot(monthly_sales.index.astype(str), monthly_sales.values, 
         marker='s', color='darkblue', linewidth=2.5, label='Monthly Sales')

# finding the peak and marking it
peak_month = monthly_sales.idxmax()
peak_value = monthly_sales.max()
plt.annotate(f'Best: R{peak_value:,}', 
             xy=(str(peak_month), peak_value),
             xytext=(str(peak_month), peak_value + 4000),
             ha='center',
             fontsize=10,
             arrowprops=dict(arrowstyle='->', color='red', lw=1.5))

plt.title("Monthly Sales Trend", fontsize=14)
plt.xlabel("Month")
plt.ylabel("Total Sales (R)")
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("charts/monthly_trend_annotated.png", dpi=300)
plt.show()

# Category bar chart 
plt.figure(figsize=(8, 5))
bars = plt.bar(cat_sales.index, cat_sales.values, 
               color=['#4CAF50', '#2196F3', '#FF9800', '#9C27B0'])

# Adding Rand amounts on top of bars
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 300,
             f'R{int(height):,}', ha='center', va='bottom', fontsize=10)

plt.title("Sales by Category", fontsize=14)
plt.xlabel("Category")
plt.ylabel("Total Sales (R)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/category_sales.png", dpi=300)
plt.show()

# Pie chart 
plt.figure(figsize=(8, 8))
plt.pie(cat_sales.values, 
        labels=cat_sales.index,
        autopct="%1.1f%%",
        startangle=90,
        explode=[0.05, 0, 0, 0],     # Making the biggest slice pop
        shadow=True,
        colors=['#4CAF50', '#2196F3', '#FF9800', '#9C27B0'])

plt.title("Sales Distribution", fontsize=14)
plt.tight_layout()
plt.savefig("charts/sales_pie_chart.png", dpi=300)
plt.show()

# Summary stats
print("\n" + "="*50)
print("QUICK SUMMARY")
print("="*50)
total_revenue = sum(cat_sales)
print(f"Total Revenue: R{total_revenue:,.0f}")
print(f"Average Monthly: R{monthly_sales.mean():,.0f}")
print(f"Best Month: {monthly_sales.idxmax()} (R{monthly_sales.max():,})")
print(f"Worst Month: {monthly_sales.idxmin()} (R{monthly_sales.min():,})")
print(f"Top Category: {cat_sales.index[0]} (R{cat_sales.iloc[0]:,})")

# growth calculation
growth = ((monthly_sales.iloc[-1] / monthly_sales.iloc[0] - 1) * 100)
print(f"Growth (Jan-Dec): {growth:.1f}%")

# Half-year comparison
first_half = monthly_sales[monthly_sales.index <= '2025-06'].sum()
second_half = monthly_sales[monthly_sales.index > '2025-06'].sum()
print(f"H1 vs H2: R{first_half:,} → R{second_half:,} ({((second_half/first_half-1)*100):.1f}% growth)")
print("="*50)

# Save summary text 
with open("charts/summary.txt", "w") as f:
    f.write(f"""
SALES ANALYSIS SUMMARY
======================
Data loaded: {len(df)} records
Time period: {df['Date'].min().strftime('%b %Y')} - {df['Date'].max().strftime('%b %Y')}

REVENUE
-------
Total: R{total_revenue:,.0f}
Monthly avg: R{monthly_sales.mean():,.0f}
Best month: {monthly_sales.idxmax()} (R{monthly_sales.max():,})
Growth rate: {growth:.1f}%

CATEGORIES
----------
Top: {cat_sales.index[0]} (R{cat_sales.iloc[0]:,})
2nd: {cat_sales.index[1]} (R{cat_sales.iloc[1]:,})
3rd: {cat_sales.index[2]} (R{cat_sales.iloc[2]:,})
4th: {cat_sales.index[3]} (R{cat_sales.iloc[3]:,})

TREND
-----
H1: R{first_half:,}
H2: R{second_half:,}
Growth: {((second_half/first_half-1)*100):.1f}%
""")

print("Summary saved: charts/summary.txt")
print("\nAll done! Check the 'charts' folder for outputs.")