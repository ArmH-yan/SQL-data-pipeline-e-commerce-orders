import pandas as pd
from sqlalchemy import create_engine, text

engine = create_engine('sqlite:///olist.db')

# List all tables and their row counts
with engine.connect() as conn:
    tables = conn.execute(
        text("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;")
    ).fetchall()

    print(f"{'Table':<25} {'Rows':>10}  {'Columns':>8}")
    print("-" * 47)
    for (name,) in tables:
        df = pd.read_sql(f"SELECT * FROM {name} LIMIT 1", conn)
        count = conn.execute(text(f"SELECT COUNT(*) FROM {name}")).scalar()
        print(f"  {name:<23} {count:>10,}  {len(df.columns):>8}")

print("\n── Order status breakdown ──────────────────────")
df = pd.read_sql("""
    SELECT
        order_status,
        COUNT(*)        AS total_orders,
        ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 1) AS pct
    FROM orders
    GROUP BY order_status
    ORDER BY total_orders DESC
""", engine)
print(df.to_string(index=False))