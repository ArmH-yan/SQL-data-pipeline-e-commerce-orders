"""
Day 1 — Load & Explore the Olist Dataset
==========================================
Goal: Understand what data you have before touching anything.

Run: python day1_explore.py
Output:
  - Printed summaries in terminal
  - schema_summary.md   (column-by-column reference table)
  - data_overview.md    (high-level dataset facts)

Setup:
  pip install pandas tabulate
"""

import pandas as pd
from pathlib import Path

pd.set_option("display.max_columns", 50)
pd.set_option("display.width", 120)
pd.set_option("display.float_format", "{:.2f}".format)

# ── Config ────────────────────────────────────────────────────────────────────

DATA_DIR = Path("data")

TABLES = {
    "customers"          : "olist_customers_dataset.csv",
    "geolocation"        : "olist_geolocation_dataset.csv",
    "order_items"        : "olist_order_items_dataset.csv",
    "payments"           : "olist_order_payments_dataset.csv",
    "reviews"            : "olist_order_reviews_dataset.csv",
    "orders"             : "olist_orders_dataset.csv",
    "products"           : "olist_products_dataset.csv",
    "sellers"            : "olist_sellers_dataset.csv",
    "category_translation": "product_category_name_translation.csv",
}

# ── Step 1: Load all CSVs ─────────────────────────────────────────────────────

print("=" * 60)
print("STEP 1 — Loading all CSVs")
print("=" * 60)

dfs = {}
for name, filename in TABLES.items():
    path = DATA_DIR / filename
    df   = pd.read_csv(path, low_memory=False)
    dfs[name] = df
    print(f"  ✓  {name:<25} {df.shape[0]:>8,} rows  x  {df.shape[1]:>2} cols")

# ── Step 2: High-level overview of each table ─────────────────────────────────

print("\n" + "=" * 60)
print("STEP 2 — df.info() for each table")
print("=" * 60)

for name, df in dfs.items():
    print(f"\n── {name.upper()} ──────────────────────────────────")
    df.info()

# ── Step 3: Descriptive statistics ───────────────────────────────────────────

print("\n" + "=" * 60)
print("STEP 3 — df.describe() for key tables")
print("=" * 60)

KEY_TABLES = ["orders", "order_items", "payments", "reviews"]

for name in KEY_TABLES:
    df = dfs[name]
    print(f"\n── {name.upper()} — numeric stats ──────────────────")
    print(df.describe())

# ── Step 4: Value counts for categorical columns ──────────────────────────────

print("\n" + "=" * 60)
print("STEP 4 — Value counts for key categorical columns")
print("=" * 60)

# Orders — status
print("\n── orders.order_status ──────────────────────────────")
print(dfs["orders"]["order_status"].value_counts())
print(dfs["orders"]["order_status"].value_counts(normalize=True).mul(100).round(1).astype(str) + "%")

# Payments — type
print("\n── payments.payment_type ────────────────────────────")
print(dfs["payments"]["payment_type"].value_counts())

# Products — category (top 15)
print("\n── products.product_category_name (top 15) ─────────")
print(dfs["products"]["product_category_name"].value_counts().head(15))

# Customers — state
print("\n── customers.customer_state (top 10) ────────────────")
print(dfs["customers"]["customer_state"].value_counts().head(10))

# Reviews — score distribution
print("\n── reviews.review_score ─────────────────────────────")
print(dfs["reviews"]["review_score"].value_counts().sort_index())

# ── Step 5: Missing values audit ─────────────────────────────────────────────

print("\n" + "=" * 60)
print("STEP 5 — Missing values per table")
print("=" * 60)

for name, df in dfs.items():
    null_counts = df.isnull().sum()
    nulls = null_counts[null_counts > 0]
    if nulls.empty:
        print(f"  {name:<25} ✓ no nulls")
    else:
        print(f"\n  {name.upper()} — columns with nulls:")
        for col, count in nulls.items():
            pct = count / len(df) * 100
            print(f"    {col:<45} {count:>6,}  ({pct:.1f}%)")

# ── Step 6: Duplicate check ───────────────────────────────────────────────────

print("\n" + "=" * 60)
print("STEP 6 — Duplicate rows per table")
print("=" * 60)

for name, df in dfs.items():
    dupes = df.duplicated().sum()
    flag  = "⚠️  DUPLICATES FOUND" if dupes > 0 else "✓ clean"
    print(f"  {name:<25} {dupes:>6,} duplicate rows   {flag}")

# ── Step 7: Date column ranges ────────────────────────────────────────────────

print("\n" + "=" * 60)
print("STEP 7 — Date ranges (orders table)")
print("=" * 60)

orders = dfs["orders"].copy()
date_cols = [c for c in orders.columns if "date" in c or "timestamp" in c]

for col in date_cols:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")
    min_d = orders[col].min()
    max_d = orders[col].max()
    nulls = orders[col].isnull().sum()
    print(f"  {col:<35} {str(min_d)[:10]}  →  {str(max_d)[:10]}   ({nulls} nulls)")

# ── Step 8: Quick joins — sanity check ───────────────────────────────────────

print("\n" + "=" * 60)
print("STEP 8 — Join sanity check")
print("=" * 60)

orders_df   = dfs["orders"]
items_df    = dfs["order_items"]
customers_df = dfs["customers"]

merged = (
    orders_df
    .merge(items_df,    on="order_id",    how="left")
    .merge(customers_df, on="customer_id", how="left")
)

print(f"  orders + order_items + customers merged: {len(merged):,} rows")
print(f"  Orders with at least 1 item:  {items_df['order_id'].nunique():,}")
print(f"  Orders with no items (nulls): {merged['product_id'].isnull().sum():,}")

# ── Step 9: Write schema summary to markdown ──────────────────────────────────

print("\n" + "=" * 60)
print("STEP 9 — Writing schema_summary.md")
print("=" * 60)

COLUMN_NOTES = {
    # orders
    "order_id"                        : "Unique order identifier (PK)",
    "customer_id"                     : "Links to customers table",
    "order_status"                    : "delivered / shipped / canceled / etc.",
    "order_purchase_timestamp"        : "When customer placed the order",
    "order_approved_at"               : "Payment approval timestamp",
    "order_delivered_carrier_date"    : "When handed to carrier",
    "order_delivered_customer_date"   : "When customer received it",
    "order_estimated_delivery_date"   : "Estimated delivery shown at purchase",
    # customers
    "customer_unique_id"              : "True unique customer (customer_id changes per order)",
    "customer_zip_code_prefix"        : "First 5 digits of zip — links to geolocation",
    "customer_city"                   : "Customer city name",
    "customer_state"                  : "2-letter state code (BR)",
    # order_items
    "product_id"                      : "Links to products table",
    "seller_id"                       : "Links to sellers table",
    "shipping_limit_date"             : "Deadline for seller to hand to carrier",
    "price"                           : "Item price in BRL",
    "freight_value"                   : "Shipping cost in BRL",
    # payments
    "payment_sequential"              : "Installment number (1 = first payment)",
    "payment_type"                    : "credit_card / boleto / voucher / debit_card",
    "payment_installments"            : "Number of installments chosen",
    "payment_value"                   : "Amount paid in BRL",
    # reviews
    "review_score"                    : "1–5 star rating from customer",
    "review_comment_title"            : "Optional short title (often null)",
    "review_comment_message"          : "Optional free-text comment (often null)",
    "review_creation_date"            : "When review form was sent to customer",
    "review_answer_timestamp"         : "When customer submitted the review",
    # products
    "product_category_name"           : "Category in Portuguese — join category_translation for English",
    "product_name_lenght"             : "Character count of product name (note: typo in source)",
    "product_description_lenght"      : "Character count of description (note: typo in source)",
    "product_photos_qty"              : "Number of product photos",
    "product_weight_g"                : "Weight in grams",
    "product_length_cm"               : "Length in cm",
    "product_height_cm"               : "Height in cm",
    "product_width_cm"                : "Width in cm",
}

lines = ["# Olist Dataset — Schema Summary\n"]
lines.append("Generated by day1_explore.py\n")

for name, df in dfs.items():
    lines.append(f"\n## {name}\n")
    lines.append(f"**Rows:** {len(df):,}  |  **Columns:** {len(df.columns)}\n")
    lines.append("| Column | Dtype | Nulls | Null % | Notes |")
    lines.append("|--------|-------|-------|--------|-------|")
    for col in df.columns:
        dtype  = str(df[col].dtype)
        nulls  = df[col].isnull().sum()
        pct    = f"{nulls / len(df) * 100:.1f}%"
        note   = COLUMN_NOTES.get(col, "")
        lines.append(f"| `{col}` | {dtype} | {nulls:,} | {pct} | {note} |")

with open("schema_summary.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print("  ✓  schema_summary.md written")

# ── Step 10: Write data_overview.md ──────────────────────────────────────────

overview_lines = [
    "# Olist Dataset — Data Overview\n",
    "## Dataset facts\n",
    f"- **Tables:** {len(dfs)}",
    f"- **Total rows across all tables:** {sum(len(df) for df in dfs.values()):,}",
    f"- **Date range:** {str(orders['order_purchase_timestamp'].min())[:10]} → {str(orders['order_purchase_timestamp'].max())[:10]}",
    f"- **Unique orders:** {dfs['orders']['order_id'].nunique():,}",
    f"- **Unique customers:** {dfs['customers']['customer_unique_id'].nunique():,}",
    f"- **Unique products:** {dfs['products']['product_id'].nunique():,}",
    f"- **Unique sellers:** {dfs['sellers']['seller_id'].nunique():,}",
    "\n## Order status breakdown\n",
]

status = dfs["orders"]["order_status"].value_counts()
pct    = dfs["orders"]["order_status"].value_counts(normalize=True).mul(100).round(1)
overview_lines.append("| Status | Count | % |")
overview_lines.append("|--------|-------|---|")
for s in status.index:
    overview_lines.append(f"| {s} | {status[s]:,} | {pct[s]}% |")

overview_lines += [
    "\n## Tables with missing values\n",
]
for name, df in dfs.items():
    nulls = df.isnull().sum().sum()
    if nulls > 0:
        overview_lines.append(f"- **{name}:** {nulls:,} total null cells")

overview_lines += [
    "\n## Key questions to answer (Days 2–5)\n",
    "1. What is the on-time delivery rate, and which states have the worst delays?",
    "2. Which product categories generate the most revenue?",
    "3. Do late deliveries lead to lower review scores?",
    "4. What time of day / day of week do orders peak?",
    "5. Which sellers have the highest cancellation rates?",
    "6. Is there a correlation between price and review score?",
]

with open("data_overview.md", "w", encoding="utf-8") as f:
    f.write("\n".join(overview_lines))

print("  ✓  data_overview.md written")

print("\n" + "=" * 60)
print("Day 1 complete!")
print("  → schema_summary.md   — full column reference")
print("  → data_overview.md    — high-level facts + questions for Day 2")
print("=" * 60)
