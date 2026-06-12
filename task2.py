import pandas as pd
file_path = (r"C:\task02\Dataset for Data Analytics 1.xlsx")
df = pd.read_excel(file_path)

print("\nDATASET OVERVIEW")
print(df.head())

print("\nTotal Rows:", len(df))
print("Total Columns:", len(df.columns))
numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns

print("\n===== BASIC STATISTICS =====")

for col in numeric_cols:
    print(f"\nColumn: {col}")
    print("Count :", df[col].count())
    print("Mean  :", round(df[col].mean(), 2))
    print("Median:", round(df[col].median(), 2))
    print("Min   :", df[col].min())
    print("Max   :", df[col].max())

print("\nOUTLIER DETECTION (IQR Method)")

for col in numeric_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[(df[col] < lower) | (df[col] > upper)]

    print(f"\n{col}: {len(outliers)} outliers found")

print("\n===== TREND ANALYSIS =====")

for col in numeric_cols:
    if df[col].is_monotonic_increasing:
        print(f"{col}: Increasing Trend")
    elif df[col].is_monotonic_decreasing:
        print(f"{col}: Decreasing Trend")
    else:
        print(f"{col}: No Clear Trend")

print("\n===== SUMMARY =====")

for col in numeric_cols:
    print(f"\n{col}")
    print(f"- Average Value: {round(df[col].mean(), 2)}")
    print(f"- Median Value: {round(df[col].median(), 2)}")
    print(f"- Range: {df[col].min()} to {df[col].max()}")

print("\nAnalysis Completed Successfully!")