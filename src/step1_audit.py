
import sys

print(sys.executable)
print(sys.version)

import pandas as pd
import numpy as np

# ── Load ──────────────────────────────────────────────────────────────────────
df = pd.read_csv('data/orders.csv')


print(df.shape)
print("=" * 60)
print("SECTION 1: Basic shape and types")
print("=" * 60)
print(f"Rows: {df.shape[0]:,}  |  Columns: {df.shape[1]}")
print()
print(df.dtypes)


print("\n" + "=" * 60)
print("SECTION 2: Missing values")
print("=" * 60)
missing = df.isnull().sum()
missing_pct = (missing / len(df) * 100).round(2)
missing_report = pd.DataFrame({'count': missing, 'pct': missing_pct})
print(missing_report[missing_report['count'] > 0])


print("\n" + "=" * 60)
print("SECTION 3: Date format inconsistency (BUG #3)")
print("=" * 60)
# A well-formed yyyy-mm-dd date starts with a 4-digit year
bad_dates = df[~df['order_date'].str.match(r'^\d{4}-\d{2}-\d{2}$')]
print(f"Rows with non-standard date format: {len(bad_dates)}")
print(bad_dates[['order_id', 'order_date']])
print(df['order_date'].head(5))

print("\n" + "=" * 60)
print("SECTION 4: Negative quantities (BUG #2)")
print("=" * 60)
neg_qty = df[df['quantity'] < 0]
print(f"Rows with negative quantity: {len(neg_qty)}")
print(neg_qty[['order_id', 'customer_id', 'category', 'quantity']].head())


print("\n" + "=" * 60)
print("SECTION 5: Near-duplicate rows (BUG #4)")
print("=" * 60)
# Exact dupes on key business fields (ignoring order_id)
dup_cols = ['customer_id', 'category', 'quantity', 'unit_price', 'order_date']
dupes = df[df.duplicated(subset=dup_cols, keep=False)]
print(f"Suspected duplicate rows: {len(dupes)}")
if len(dupes) > 0:
    print(dupes[dup_cols + ['order_id']].sort_values(dup_cols).head(8))


print("\n" + "=" * 60)
print("SECTION 6: Numeric sanity checks")
print("=" * 60)
print(df[['quantity', 'unit_price', 'gross_revenue', 'net_revenue', 'discount_pct']].describe().round(2))

# Check: net_revenue should equal gross_revenue minus discount_amount
df['calc_net'] = (df['gross_revenue'] - df['discount_amount']).round(2)
print(df[['gross_revenue','discount_amount','calc_net']])
mismatch = df[abs(df['calc_net'] - df['net_revenue']) > 0.01]
print(f"\nRows where net_revenue != gross - discount: {len(mismatch)}")



print("\n" + "=" * 60)
print("SECTION 7: Cardinality check (categorical columns)")
print("=" * 60)
for col in ['category', 'region', 'customer_type', 'payment_method']:
    print(f"\n{col} ({df[col].nunique()} unique values):")
    print(df[col].value_counts())


