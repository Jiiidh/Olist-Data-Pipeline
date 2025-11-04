
import pandas as pd
from sqlalchemy import create_engine


df = pd.read_csv("data/merged_olist_data.csv")

print("Original shape:", df.shape)

df = df.drop_duplicates()


date_cols = [col for col in df.columns if "date" in col]
for col in date_cols:
    df[col] = pd.to_datetime(df[col], errors="coerce")

df = df.fillna({
    "customer_city": "Unknown",
    "customer_state": "Unknown"
})


df = df.dropna(subset=["order_id", "customer_id"])

print("Cleaned shape:", df.shape)

username = "postgres"
password = "1234"
host = "localhost"
port = "5432"
database = "olistdb"

engine = create_engine(f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}")


table_name = "olist_orders_cleaned"

df.to_sql(table_name, engine, if_exists="replace", index=False)

print(f"✅ Data successfully loaded into PostgreSQL table '{table_name}'")
