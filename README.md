#  Olist Data Pipeline – ETL Project

##  Project Overview
This project was developed as part of an online assessment for a **Python Developer / Data Engineer Internship**.  
The goal is to build an **end-to-end ETL data pipeline** using Python and PostgreSQL.

The pipeline:
- Reads and merges data from multiple CSV sources.  
- Cleans and transforms the data.  
- Loads the processed data into a local PostgreSQL database.  
- Creates analytics-ready tables such as:
  - Sales summary by customer and region  
  - Delivery performance summary  

---

##  Tech Stack
- **Python** → Pandas, SQLAlchemy, Psycopg2  
- **PostgreSQL** → Data storage and analytics  
- **Prefect** → Flow orchestration (simulated locally)

---

##  Project Structure
Olist-Data-Pipeline/
│
├── etl_step2_merge.py # Merges all source files
├── etl_step3_clean_load.py # Cleans and loads data into PostgreSQL
├── etl_step4_analytics.py # Creates analytics tables
├── prefect_flow.py # Simulated Prefect orchestration
└── data/ # Folder containing all dataset files

---

##  Steps to Run the Project

### 1️⃣ Setup Environment
Install the required dependencies:

pip install pandas sqlalchemy psycopg2 prefect
2️⃣ Prepare Data
Unzip all provided datasets and place them inside the data/ folder:


data/
 ├── olist_orders_dataset.csv
 ├── olist_order_items_dataset.csv
 ├── olist_customers_dataset.csv
3️⃣ Run the ETL Pipeline
Step 1 – Merge Data

python etl_step2_merge.py
Step 2 – Clean and Load Data into PostgreSQL

python etl_step3_clean_load.py
Step 3 – Create Analytics Tables

python etl_step4_analytics.py
Run Entire Pipeline at Once

python prefect_flow.py
  Analytics Tables Created
sales_summary – Summarizes total orders by customer state

delivery_performance – Calculates average delivery days by state

🏁 Sample Output

⚙️ Running ETL pipeline locally (Prefect-style orchestration simulated)...
➡️ Step 1: Merging data files...
✅ Data merged successfully!
➡️ Step 2: Cleaning and loading into PostgreSQL...
✅ Data cleaned and loaded into database!
➡️ Step 3: Creating analytics tables...
✅ Analytics tables created successfully!
🎯 Pipeline completed end-to-end successfully!

---

## 📁 Submission Contents
This project folder includes:
- All ETL Python scripts
- SQL scripts for analytics tables
- Grafana dashboard screenshots
- README with instructions

---



Below are key steps and outputs from the project:


 **Grafana Dashboards**
   - Orders by State  
     ![Orders by State](screenshots/4_grafana_orders_by_state.png)
   - Average Delivery Time  
     ![Avg Delivery](screenshots/5_grafana_avg_delivery.png)
   - Monthly Sales Trend  
     ![Monthly Trend](screenshots/6_grafana_sales_trend.png)
   - Top 10 Customers  
     ![Top Customers](screenshots/7_grafana_top_customers.png)

✅ Developed by **Ramani** for KaStack Internship Assessment.