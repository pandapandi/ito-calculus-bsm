
# from historical_data import (
#     load_historical_data,
#     get_available_timestamps,
#     get_historical_snapshot
# )

# FILE_PATH = "data/jun14_option_chain_data.xlsx"

# df = load_historical_data(FILE_PATH)

# timestamps = get_available_timestamps(df)

# print("Rows:", len(df))
# print("Unique snapshots:", len(timestamps))
# print("First snapshot:", timestamps[0])
# print("Last snapshot:", timestamps[-1])

# sample = get_historical_snapshot(df, timestamps[0])

# print("\nSample snapshot rows:", len(sample))

# print(
#     sample[
#         ["timestamp", "strike_price", "c_oi",
#          "p_oi", "cg_iv", "pg_iv", "pcr"]
#     ].head()
# )


import pandas as pd

FILE_PATH = "data/jun14_option_chain_data.xlsx"

df = pd.read_excel(FILE_PATH)

print("\nNON-NULL COUNTS:")
print(df.count().to_string())

print("\nTIMESTAMP COLUMN VALUES:")
for col in ["timestamp", "Unnamed: 31", "Unnamed: 32"]:
    if col in df.columns:
        valid = df[df[col].notna()]
        print(f"\n{col}: {len(valid)} non-null rows")
        print(valid[[col]].head(5).to_string())

print("\nROWS WITH A NON-EMPTY UNNAMED: 32:")
if "Unnamed: 32" in df.columns:
    valid = df[df["Unnamed: 32"].notna()]
    print(valid.head(5).to_string())

print("\nROWS WITH A NON-EMPTY TIMESTAMP:")
valid = df[df["timestamp"].notna()]
print(valid.head(5).to_string())
print("\nLast 5:")
print(valid.tail(5).to_string())
