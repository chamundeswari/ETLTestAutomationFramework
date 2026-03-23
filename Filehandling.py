import pandas as pd
import functools as ft
import operator
#1.load the files
source_df = pd.read_csv("C:/Users/chamu/Desktop/Python/File handling/customer_src.csv")
target_df = pd.read_csv("C:/Users/chamu/Desktop/Python/File handling/customer_tgt.csv")
#2.Filter the data
src_activ_data = source_df[source_df["is_active"]=="Y"]
tgt_activ_data = target_df[target_df["active_flag"]==True]
#3.Map dictionary
mapp = pd.read_excel("C:/Users/chamu/Desktop/Python/File handling/mapping.xlsx")
map_dict = dict(zip(mapp["src_col"],mapp["tgt_col"]))
src_active = src_activ_data.rename(columns=map_dict)
#print(src)
#4.Find common columns
common_cols = list(map_dict.values())
#print("common column:",common_cols)
#5.sort values
src_active = src_active[common_cols].sort_values(by=common_cols).reset_index(drop=True)
tgt_active = tgt_activ_data[common_cols].sort_values(by=common_cols).reset_index(drop=True)
src_active["full_name"] = src_active["full_name"].str.strip().str.upper()
src_active['birth_date'] = pd.to_datetime(src_active['birth_date'],format="%Y-%m-%d",errors="coerce")
src_active['birth_date'] = src_active['birth_date'].dt.strftime("%d-%m-%Y")
src_active['active_flag'] = src_active['active_flag'].map({'Y':True,'N':False})
#print(src_active)
#print(tgt_active)

# Convert full_name in target to same format as source for comparison
tgt_active['full_name'] = tgt_active['full_name'].str.strip().str.upper()

# Convert location to lower for comparison (optional)
src_active['location_cmp'] = src_active['location'].str.strip().str.lower()
tgt_active['location_cmp'] = tgt_active['location'].str.strip().str.lower()

# Create temporary columns for comparison if needed
src_active['birth_date_cmp'] = src_active['birth_date']
tgt_active['birth_date_cmp'] = tgt_active['birth_date']

src_active['active_flag_cmp'] = src_active['active_flag']
tgt_active['active_flag_cmp'] = tgt_active['active_flag']

# -----------------------------
# 2️⃣ Find common columns for comparison
# -----------------------------
compare_cols = ['full_name', 'birth_date_cmp', 'location_cmp', 'active_flag_cmp']

# -----------------------------
# 3️⃣ Merge Source & Target on Primary Key
# -----------------------------
merged = src_active.merge(
    tgt_active,
    on='customer_id',
    how='outer',
    suffixes=('_src', '_tgt'),
    indicator=True
)

# -----------------------------
# 4️⃣ Compare dynamically
# -----------------------------
mismatch_conditions = [
    merged[f"{col}_src"] != merged[f"{col}_tgt"]
    for col in compare_cols
]

any_mismatch = ft.reduce(operator.or_, mismatch_conditions)

# Include missing records in either side
final_mismatch = merged[(merged['_merge'] != 'both') | any_mismatch]

# -----------------------------
# 5️⃣ Display mismatched records
# -----------------------------
if final_mismatch.empty:
    print("✅ Source and Target match perfectly!")
else:
    print("❌ Mismatched Records Found:\n")
    print(final_mismatch[[
        'customer_id'] +
        [f"{col}_src" for col in compare_cols] +
        [f"{col}_tgt" for col in compare_cols] +
        ['_merge']
    ])






