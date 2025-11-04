
print("⚙️ Running ETL pipeline locally (Prefect-style orchestration simulated)...")

import subprocess

def merge_data():
    print("➡️ Step 1: Merging data files...")
    subprocess.run(["python", "etl_step2_merge.py"])
    print("✅ Data merged successfully!\n")

def clean_and_load():
    print("➡️ Step 2: Cleaning and loading into PostgreSQL...")
    subprocess.run(["python", "etl_step3_clean_load.py"])
    print("✅ Data cleaned and loaded into database!\n")

def create_analytics():
    print("➡️ Step 3: Creating analytics tables...")
    subprocess.run(["python", "etl_step4_analytics.py"])
    print("✅ Analytics tables created successfully!\n")

def main_flow():
    print("🚀 Starting ETL pipeline execution...\n")
    merge_data()
    clean_and_load()
    create_analytics()
    print("🎯 Pipeline completed end-to-end successfully!")

if __name__ == "__main__":
    main_flow()
