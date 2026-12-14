import numpy as np
import pandas as pd

# ==========================================
# 1. SETUP & DATA CREATION
# ==========================================
# Series (1D)
s = pd.Series([10, 20, 30], index=["a", "b", "c"])

# DataFrame (2D) - includes a duplicate row and a missing value (NaN) for cleaning
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve", "Alice"],
    "Age": [25, 30, np.nan, 35, 28, 25],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "IT"],
    "Salary":3,
    "Join_Date": [
        "2023-01-15",
        "2022-05-20",
        "2023-08-10",
        "2021-11-01",
        "2024-02-14",
        "2023-01-15",
    ],
}
df = pd.DataFrame(data)

# ==========================================
# 2. INSPECTING DATA
# ==========================================
print("--- Initial Shape & Info ---")
print(f"Shape: {df.shape}")
print(df.head(3), "\n")
print(df.describe(), "\n")

# ==========================================
# 3. DATA CLEANING
# ==========================================
# Remove duplicate rows
df = df.drop_duplicates().copy()

# Fill missing Age with the column mean and convert to integer
df["Age"] = df["Age"].fillna(df["Age"].mean()).astype(int)

# Rename column
df = df.rename(columns={"Salary": "Annual_Salary"})

# ==========================================
# 4. MODIFYING, TRANSFORMING & TIME SERIES
# ==========================================
# Vectorized math for a new column
df["Bonus"] = df["Annual_Salary"] * 0.10

# Apply custom logic (.apply)
df["Seniority"] = df["Age"].apply(lambda x: "Senior" if x >= 30 else "Junior")

# Map dictionary values (.map)
dept_codes = {"IT": 101, "HR": 102, "Finance": 103}
df["Dept_Code"] = df["Department"].map(dept_codes)

# Time Series: Convert string to datetime and extract year
df["Join_Date"] = pd.to_datetime(df["Join_Date"])
df["Join_Year"] = df["Join_Date"].dt.year

# Sort values and drop temporary column
df = df.sort_values(by="Annual_Salary", ascending=False)
df = df.drop(columns=["Dept_Code"])

# ==========================================
# 5. SELECTING & FILTERING
# ==========================================
# Label-based (.loc) and position-based (.iloc) selection
first_row_name = df.loc[df.index[0], "Name"]
top_two_subset = df.iloc[0:2, 0:3]

# Conditional filtering (IT employees earning > 75,000)
it_high_earners = df[(df["Department"] == "IT") & (df["Annual_Salary"] > 75000)]

# ==========================================
# 6. GROUPING, AGGREGATION & PIVOT TABLES
# ==========================================
# GroupBy summary
dept_summary = df.groupby("Department").agg(
    Avg_Salary=("Annual_Salary", "mean"),
    Max_Age=("Age", "max"),
    Employee_Count=("Name", "count"),
)

# Value counts
dept_counts = df["Department"].value_counts()

# Pivot table
pivot = df.pivot_table(
    values="Annual_Salary",
    index="Department",
    columns="Seniority",
    aggfunc="mean",
    fill_value=0,
)

# ==========================================
# 7. MERGING & CONCATENATING
# ==========================================
df_managers = pd.DataFrame(
    {"Department": ["IT", "HR", "Finance"], "Manager": ["Grace", "Heidi", "Ivan"]}
)

# Left join on Department
merged_df = pd.merge(df, df_managers, on="Department", how="left")

# Concatenate (stacking first 2 rows with last 2 rows)
concat_df = pd.concat([merged_df.head(2), merged_df.tail(2)], ignore_index=True)

# ==========================================
# 8. OUTPUT & FILE I/O
# ==========================================
print("--- Final Merged DataFrame ---")
print(merged_df, "\n")

print("--- Department Summary (GroupBy) ---")
print(dept_summary, "\n")

print("--- Pivot Table ---")
print(pivot, "\n")

# Export to CSV (uncomment to save file locally)
# merged_df.to_csv("final_employees.csv", index=False)
# df_from_csv = pd.read_csv("final_employees.csv")
