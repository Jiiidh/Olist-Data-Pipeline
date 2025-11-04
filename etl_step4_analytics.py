
import pandas as pd
from sqlalchemy import create_engine


username = "postgres"
password = "1234"  
host = "localhost"
port = "5432"
database = "olistdb"


engine = create_engine(f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}")


query = "SELECT * FROM public.olist_orders_cleaned"
df = pd.read_sql(query, engine)

print("Data loaded for analytics:", df.shape)


sales_summary = df.groupby("customer_state").size().reset_index(name="total_orders")
sales_summary.to_sql("sales_summary", engine, if_exists="replace", index=False)
print("✅ Created table: sales_summary")


if "order_delivered_customer_date" in df.columns and "order_purchase_timestamp" in df.columns:
    df["order_delivered_customer_date"] = pd.to_datetime(df["order_delivered_customer_date"], errors="coerce")
    df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"], errors="coerce")
    df["delivery_time_days"] = (df["order_delivered_customer_date"] - df["order_purchase_timestamp"]).dt.days

    delivery_perf = df.groupby("customer_state")["delivery_time_days"].mean().reset_index(name="avg_delivery_days")
    delivery_perf.to_sql("delivery_performance", engine, if_exists="replace", index=False)
    print("✅ Created table: delivery_performance")
else:
    print("⚠️ Required delivery columns not found — skipping delivery analytics.")

print("🎯 All analytics tables created successfully!")
