
import pandas as pd

# ============================================================
# SELF-ASSESSMENT
#
# 1. The most ambiguous decision is whether to drop or fill
#    missing values. I would want to know why the information
#    is missing and whether it affects important business data.
#
# 2. My comments explain why I made each cleaning decision,
#    so someone unfamiliar with the dataset can understand it.
#
# 3. I noticed that some sales quantities were unusually high.
#    This showed me how data-entry errors can affect business
#    statistics and why cleaning data is important.
# ============================================================


# ============================================================
# EXERCISE 1: INSPECT THE DATA
# ============================================================

df = pd.read_csv("data/messy_sales.csv")

print("\nEXERCISE 1: DATA INFORMATION")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

# Data quality issues observed:
# 1. Some columns have missing values, which can affect analysis.
# 2. Some columns have incorrect data types, such as object
#    instead of numeric or datetime.
# 3. Some date entries may have inconsistent formats or invalid
#    values that need to be corrected.


# ============================================================
# EXERCISE 2: STANDARDIZE COLUMN NAMES
# ============================================================

df.columns = df.columns.str.lower().str.replace(" ", "_")

print("\nEXERCISE 2: UPDATED COLUMN NAMES")
print(df.columns.tolist())


# ============================================================
# EXERCISE 3: HANDLE MISSING VALUES
# ============================================================

print("\nEXERCISE 3: HANDLE MISSING VALUES")

print("Shape before cleaning:", df.shape)

# Drop rows missing essential identifiers because orders
# without an ID or date cannot be reliably tracked.
df = df.dropna(subset=["order_id", "order_date"])

# Fill missing numeric values with their column mean.
# This preserves rows when only a numerical measurement
# is missing and the column is already stored numerically.
numeric_columns = df.select_dtypes(include="number").columns

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].mean())

print("Shape after cleaning:", df.shape)

print("\nRemaining Missing Values:")
print(df.isnull().sum())


# ============================================================
# EXERCISE 4: FIX DATA TYPES
# ============================================================

print("\nEXERCISE 4: FIX DATA TYPES")

# Convert order dates into datetime format.
# Invalid or inconsistent dates become NaT.
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)

print("Dates converted to NaT:", df["order_date"].isna().sum())

# Remove dollar signs and commas before converting prices.
df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

# Convert quantity sold into whole numbers.
df["quantity_sold"] = df["quantity_sold"].astype(int)

# Create revenue by multiplying price by quantity.
df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)

print("\nUpdated Data Types:")
print(df.dtypes)


# ============================================================
# EXERCISE 5: CHECK DUPLICATES
# ============================================================

print("\nEXERCISE 5: CHECK DUPLICATES")

print("Duplicate rows:", df.duplicated().sum())

# Remove duplicate rows so orders are not counted twice.
df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)


# ============================================================
# EXERCISE 6: DESCRIBE THE DATA
# ============================================================

print("\nEXERCISE 6: DESCRIPTIVE STATISTICS")
print(df.describe())

# Suspicious statistics to investigate:
# 1. A quantity_sold value of 9,999 is unrealistic and appears
#    to be a placeholder rather than a legitimate order.
# 2. Negative revenue may appear unusual, but it can represent
#    customer returns and refunded purchases.
#
# Business explanations:
# A very high quantity could be a data-entry mistake.
# Negative revenue can reflect returned products.

# Remove the 9,999 placeholder because it is not a real order.
# Keep negative revenues because they represent real returns.
df = df[df["quantity_sold"] != 9999]

print("\nShape after removing placeholder quantities:", df.shape)


# ============================================================
# EXERCISE 7: SAVE CLEANED DATA
# ============================================================

print("\nEXERCISE 7: SAVE CLEANED DATA")

# Save the cleaned dataset without the DataFrame index.
df.to_csv("data/clean_sales.csv", index=False)

print("Cleaned CSV successfully saved!")

# Reload the CSV to check the exported file.
reloaded = pd.read_csv("data/clean_sales.csv")

print("\nReloaded CSV Information:")
reloaded.info()

# Reload with parse_dates to restore the datetime data type.
reloaded = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

print("\nFinal Data Types:")
print(reloaded.dtypes)

print("\nFinal Dataset Shape:")
print(reloaded.shape)
