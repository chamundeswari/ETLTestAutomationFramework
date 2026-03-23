import pandas as pd

# -------------------------------
# File Paths
# -------------------------------

source_file = "C:/Users/chamu/Desktop/Python/File handling/src_tgt_val/src_file.xlsx"      # source file (CSV or Excel)
target_file = "C:/Users/chamu/Desktop/Python/File handling/src_tgt_val/tgt_file.xlsx"      # target file

# If Excel files use:
# source_file = "source.xlsx"
# target_file = "target.xlsx"

# -------------------------------
# Read Files
# -------------------------------
# If Csv use:
#src_df = pd.read_csv(source_file)
#tgt_df = pd.read_csv(target_file)


src_df = pd.read_excel(source_file)
tgt_df = pd.read_excel(target_file)

# -------------------------------
# 1. Row Count Validation
# -------------------------------

src_count = len(src_df)
tgt_count = len(tgt_df)

rowcount_result = "PASS" if src_count == tgt_count else "FAIL"
#print(rowcount_result)

# -------------------------------
# 2. Duplicate Check
# -------------------------------

src_duplicates = src_df[src_df.duplicated()]
tgt_duplicates = tgt_df[tgt_df.duplicated()]
#print(tgt_duplicates)

# -------------------------------
# 3. Null Value Check
# -------------------------------

src_nulls = src_df.isnull().sum()
tgt_nulls = tgt_df.isnull().sum()
#print(tgt_nulls)
# -------------------------------
# 4. Data Comparison
# -------------------------------

# sort columns for safe comparison
src_df_sorted = src_df.sort_values(by=list(src_df.columns)).reset_index(drop=True)
tgt_df_sorted = tgt_df.sort_values(by=list(tgt_df.columns)).reset_index(drop=True)

# find mismatches
mismatch = src_df_sorted.compare(tgt_df_sorted)
print(mismatch)
'''
# -------------------------------
# 5. Create Validation Report
# -------------------------------

summary = pd.DataFrame({
    "Check": ["Row Count"],
    "Source": [src_count],
    "Target": [tgt_count],
    "Result": [rowcount_result]
})

# -------------------------------
# 6. Write Results to Excel
# -------------------------------

with pd.ExcelWriter("ETL_Validation_Report.xlsx") as writer:

    summary.to_excel(writer, sheet_name="Summary", index=False)
    src_duplicates.to_excel(writer, sheet_name="Source_Duplicates", index=False)
    tgt_duplicates.to_excel(writer, sheet_name="Target_Duplicates", index=False)

    src_nulls.to_frame("Null_Count").to_excel(writer, sheet_name="Source_Nulls")
    tgt_nulls.to_frame("Null_Count").to_excel(writer, sheet_name="Target_Nulls")

    mismatch.to_excel(writer, sheet_name="Data_Mismatch")

print("ETL Validation Completed. Report Generated.") '''