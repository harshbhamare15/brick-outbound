import pandas as pd

# 1. Read the file
df = pd.read_csv("leads.csv")
print(f"Loaded {len(df)} rows")

# 2. Remove rows that are exact duplicates of an earlier row
df = df.drop_duplicates()
print(f"After removing duplicates: {len(df)} rows")

# 3. Keep only rows whose title contains Director, Head or Founder
pattern = r"\b(?:Director|Head|Founder)\b"
keep = df["title"].str.contains(pattern, case=False, regex=True, na=False)
df = df[keep]
print(f"After title filter: {len(df)} rows")

# 4. Save the result
df.to_csv("filtered.csv", index=False)
print("Saved to filtered.csv")