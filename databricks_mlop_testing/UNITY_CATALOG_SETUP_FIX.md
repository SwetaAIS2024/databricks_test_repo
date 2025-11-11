# 🔧 Unity Catalog Setup - Quick Fix Guide

## 🎯 The Problem
You got this error when creating catalogs:
```
Metastore storage root URL does not exist. Default Storage is enabled in your account...
```

## ✅ The Solution
**Use your existing catalogs!** Your workspace already has Unity Catalog enabled with these catalogs:
- `main` ✅
- `main_sw` ✅
- `workspace` ✅
- `samples` (system)
- `system` (system)

---

## 📝 Step-by-Step Setup

### Step 1: Create Schema via Databricks UI

1. **Open Databricks SQL Editor**:
   - Go to: https://dbc-8c7b598d-3d39.cloud.databricks.com
   - Click **SQL Editor** in left sidebar (or go to **Data** → **Create**)

2. **Run this SQL**:
```sql
-- Create schema in main catalog
USE CATALOG main;

CREATE SCHEMA IF NOT EXISTS db_testing_schema
COMMENT 'Schema for databricks_mlop_testing project';
```

3. **Verify**:
```sql
SHOW SCHEMAS IN CATALOG main;
```

---

### Step 2: Create Inference Table

**Run this in SQL Editor**:
```sql
USE CATALOG main;
USE SCHEMA db_testing_schema;

CREATE TABLE IF NOT EXISTS predictions (
    prediction_id BIGINT GENERATED ALWAYS AS IDENTITY,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),
    model_version STRING,
    
    -- Input features (adjust based on your actual model)
    pickup_zip INT,
    dropoff_zip INT,
    trip_distance DOUBLE,
    
    -- Prediction output  
    predicted_fare DOUBLE,
    
    -- Metadata
    model_name STRING,
    model_alias STRING,
    run_id STRING
) 
COMMENT 'Batch inference predictions table for monitoring';
```

4. **Verify table created**:
```sql
SHOW TABLES IN SCHEMA main.db_testing_schema;
DESCRIBE TABLE main.db_testing_schema.predictions;
```

---

### Step 3: Update Project Configuration

✅ **Already done!** I've updated your `databricks.yml` to use existing catalogs:
- **dev**: uses `main` catalog
- **staging**: uses `main` catalog  
- **prod**: uses `main_sw` catalog
- **test**: uses `workspace` catalog

---

### Step 4: Update Inference Table Reference

Find all references to inference table in your project and update them:

**Current value during setup**: `db.inference.table`  
**Should be**: `main.db_testing_schema.predictions`

#### Files to check and update:

1. **`project_params.json`**:
```json
{
  "inference_table_name": "main.db_testing_schema.predictions"
}
```

2. **`resources/monitoring-resource.yml`**: Update inference table reference

3. **`deployment/batch_inference/notebooks/BatchInference.py`**: Update output table

---

## 🚀 Quick Setup Commands

### After creating schema and table in UI, run:

```powershell
# Navigate to project directory
cd databricks_mlop_testing\databricks_mlop_testing

# Validate configuration
..\..\databricks.exe bundle validate

# Deploy to dev environment
..\..\databricks.exe bundle deploy -t dev

# List available jobs
..\..\databricks.exe bundle run -t dev --list
```

---

## 🔍 Alternative: Create via CLI (if UI doesn't work)

If you prefer CLI, create a notebook in Databricks and run the SQL there:

```powershell
# Create a simple setup notebook
.\databricks.exe workspace import setup_uc.sql /Users/e1350675@u.nus.edu/setup_uc.sql --language SQL
```

Then open the notebook in UI and execute it.

---

## ✅ Verification Checklist

After setup, verify:

- [ ] Schema `db_testing_schema` exists in `main` catalog
- [ ] Table `main.db_testing_schema.predictions` exists
- [ ] `databricks.yml` uses existing catalogs (`main`, `main_sw`, `workspace`)
- [ ] `project_params.json` has correct inference table name
- [ ] Bundle validates without errors: `databricks.exe bundle validate`

---

## 🎯 Summary

**What changed:**
1. ✅ Using existing catalog `main` instead of creating new ones
2. ✅ Create schema `db_testing_schema` in existing catalog
3. ✅ Create table `main.db_testing_schema.predictions`
4. ✅ Updated `databricks.yml` to use existing catalogs

**Why this works:**
- Avoids metastore storage configuration issues
- Uses Unity Catalog features already enabled in your workspace
- Simpler setup for single-workspace development

---

## 📚 Next Steps

1. ✅ Run SQL commands in Databricks SQL Editor to create schema and table
2. ✅ Update `project_params.json` with correct inference table name
3. ✅ Validate: `databricks.exe bundle validate`
4. ✅ Deploy: `databricks.exe bundle deploy -t dev`
5. ✅ Run jobs: `databricks.exe bundle run -t dev <job-name>`

---

**Need Help?**
- Check if schema exists: `SHOW SCHEMAS IN CATALOG main;`
- Check if table exists: `SHOW TABLES IN SCHEMA main.db_testing_schema;`
- View table details: `DESCRIBE TABLE main.db_testing_schema.predictions;`
