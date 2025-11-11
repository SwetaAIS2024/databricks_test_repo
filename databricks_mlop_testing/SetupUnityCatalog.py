# Databricks notebook source
# MAGIC %md
# MAGIC # Unity Catalog Setup for MLOps Stack
# MAGIC 
# MAGIC This notebook creates the required schema and inference table for your MLOps project.

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 1: Create Schema

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Create schema in main catalog
# MAGIC CREATE SCHEMA IF NOT EXISTS main.db_testing_schema
# MAGIC COMMENT 'Schema for databricks_mlop_testing project';

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Verify schema created
# MAGIC SHOW SCHEMAS IN CATALOG main;

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2: Create Predictions Table

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS main.db_testing_schema.predictions (
# MAGIC     prediction_id BIGINT GENERATED ALWAYS AS IDENTITY,
# MAGIC     timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),
# MAGIC     model_version STRING,
# MAGIC     
# MAGIC     -- Input features for NYC taxi fare prediction
# MAGIC     pickup_zip INT,
# MAGIC     dropoff_zip INT,
# MAGIC     trip_distance DOUBLE,
# MAGIC     
# MAGIC     -- Prediction output  
# MAGIC     predicted_fare DOUBLE,
# MAGIC     
# MAGIC     -- Metadata
# MAGIC     model_name STRING,
# MAGIC     model_alias STRING,
# MAGIC     run_id STRING
# MAGIC ) 
# MAGIC COMMENT 'Batch inference predictions table for monitoring';

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Verify table created
# MAGIC SHOW TABLES IN SCHEMA main.db_testing_schema;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- View table structure
# MAGIC DESCRIBE TABLE EXTENDED main.db_testing_schema.predictions;

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 3: Test Insert (Optional)

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Test inserting a sample record
# MAGIC INSERT INTO main.db_testing_schema.predictions 
# MAGIC (model_version, pickup_zip, dropoff_zip, trip_distance, predicted_fare, model_name, model_alias, run_id)
# MAGIC VALUES 
# MAGIC ('1.0', 10001, 10002, 5.5, 25.50, 'databricks_mlop_testing-model', 'champion', 'test-run-001');

# COMMAND ----------

# MAGIC %sql
# MAGIC -- View the inserted data
# MAGIC SELECT * FROM main.db_testing_schema.predictions LIMIT 10;

# COMMAND ----------

# MAGIC %md
# MAGIC ## ✅ Setup Complete!
# MAGIC 
# MAGIC Your Unity Catalog resources are now ready:
# MAGIC - **Catalog**: `main` (existing)
# MAGIC - **Schema**: `main.db_testing_schema` ✅
# MAGIC - **Table**: `main.db_testing_schema.predictions` ✅
# MAGIC 
# MAGIC ### Next Steps:
# MAGIC 1. Go back to your local terminal
# MAGIC 2. Run: `cd databricks_mlop_testing\databricks_mlop_testing`
# MAGIC 3. Run: `..\..\databricks.exe bundle validate`
# MAGIC 4. Run: `..\..\databricks.exe bundle deploy -t dev`
