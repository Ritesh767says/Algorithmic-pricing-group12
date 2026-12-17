python .\inspect_data.pyimport pandas as pd

file_path = "final_dataset.xlsx"

print("Reading dataset...")

# Read the Excel file
df = pd.read_excel(file_path)

print("\n========== DATASET OVERVIEW ==========")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\n========== COLUMN NAMES ==========")
for col in df.columns:
    print(col)

print("\n========== FIRST 5 ROWS ==========")
print(df.head())

print("\n========== DATA TYPES ==========")
print(df.dtypes)

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

print("\n========== DATE COLUMN CANDIDATES ==========")
for col in df.columns:
    if "date" in str(col).lower():
        print(f"\nColumn: {col}")
        print(df[col].head())