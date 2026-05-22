
Bug 1 (missing region):    149 rows  (2.92 %)
Bug 2 (negative qty):      106 rows
Bug 3 (bad date format):   145 rows
Bug 4 (near-duplicates):   216 rows

Cleaning plan:
1. Dates   → parse both formats using pd.to_datetime(errors='coerce')
2. Qty     → filter out rows where quantity < 0
3. Region  → fill with 'Unknown' or impute from customer_id history
4. Dupes   → drop on [customer_id, category, quantity, unit_price, order_date]
