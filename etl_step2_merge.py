
import pandas as pd


orders = pd.read_csv("data/olist_orders_dataset.csv")
order_items = pd.read_csv("data/olist_order_items_dataset.csv")
customers = pd.read_csv("data/olist_customers_dataset.csv")

orders_items_merged = pd.merge(order_items, orders, on="order_id", how="inner")


final_df = pd.merge(orders_items_merged, customers, on="customer_id", how="inner")


print("Final merged shape:", final_df.shape)
print(final_df.head())


final_df.to_csv("data/merged_olist_data.csv", index=False)
