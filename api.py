from fastapi import FastAPI
import pandas as pd

app = FastAPI(title="Olist Data API", description="Serve Olist dataset as JSON", version="1.0")

@app.get("/api/orders")
def get_orders():
    """Return all orders as JSON"""
    try:
        
        df = pd.read_csv("data/olist_orders_dataset.csv")

        
        df = df.replace([float('inf'), float('-inf')], None)
        df = df.fillna("null")

        return df.to_dict(orient="records")

    except Exception as e:
        return {"error": str(e)}

@app.get("/")
def home():
    return {"message": "Welcome to Olist Data API. Visit /api/orders to see data."}
