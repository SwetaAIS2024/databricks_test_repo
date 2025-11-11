"""
Unity Catalog Setup Script for MLOps Stack
Run this to create required schemas and tables
"""

# Create schema in main catalog
print("Creating schema in main catalog...")
import subprocess
import sys

def run_sql(sql_command):
    """Execute SQL command via Databricks CLI"""
    cmd = [
        ".\\databricks.exe",
        "execute",
        "--language", "sql",
        "--statement", sql_command
    ]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        print(f"✅ Success: {sql_command[:50]}...")
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e.stderr}")
        return None

# Step 1: Create schema
print("\n1️⃣ Creating schema 'db_testing_schema' in catalog 'main'...")
run_sql("CREATE SCHEMA IF NOT EXISTS main.db_testing_schema COMMENT 'Schema for databricks_mlop_testing project'")

# Step 2: Create predictions table
print("\n2️⃣ Creating 'predictions' table...")
create_table_sql = """
CREATE TABLE IF NOT EXISTS main.db_testing_schema.predictions (
    prediction_id BIGINT GENERATED ALWAYS AS IDENTITY,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),
    model_version STRING,
    feature_1 DOUBLE,
    feature_2 DOUBLE,
    feature_3 DOUBLE,
    prediction DOUBLE,
    model_name STRING,
    run_id STRING
) COMMENT 'Batch inference predictions table'
"""
run_sql(create_table_sql)

# Step 3: Verify
print("\n3️⃣ Verifying setup...")
schemas = run_sql("SHOW SCHEMAS IN CATALOG main")
print("Schemas in main catalog:")
print(schemas)

tables = run_sql("SHOW TABLES IN SCHEMA main.db_testing_schema")
print("\nTables in main.db_testing_schema:")
print(tables)

print("\n✅ Unity Catalog setup complete!")
print("\nNext steps:")
print("1. Update inference table name in your project config")
print("2. Run: cd databricks_mlop_testing\\databricks_mlop_testing")
print("3. Run: ..\\..\\databricks.exe bundle validate")
print("4. Run: ..\\..\\databricks.exe bundle deploy -t dev")
