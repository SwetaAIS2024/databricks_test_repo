-- Unity Catalog Setup for MLOps Stack
-- Run this in Databricks SQL Editor or via notebook

-- ============================================
-- STEP 1: Create Schema in main catalog
-- ============================================
USE CATALOG main;

CREATE SCHEMA IF NOT EXISTS db_testing_schema
COMMENT 'Schema for databricks_mlop_testing project';

-- ============================================
-- STEP 2: Create Inference Table
-- ============================================
USE SCHEMA db_testing_schema;

CREATE TABLE IF NOT EXISTS predictions (
    prediction_id BIGINT GENERATED ALWAYS AS IDENTITY,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),
    model_version STRING,
    
    -- Input features (adjust based on your model)
    feature_1 DOUBLE,
    feature_2 DOUBLE,
    feature_3 DOUBLE,
    
    -- Prediction output
    prediction DOUBLE,
    
    -- Metadata
    model_name STRING,
    run_id STRING
) 
COMMENT 'Batch inference predictions table for monitoring';

-- ============================================
-- STEP 3: Verify Setup
-- ============================================
SHOW SCHEMAS IN CATALOG main;
SHOW TABLES IN SCHEMA main.db_testing_schema;

-- ============================================
-- STEP 4: Grant Permissions (Optional)
-- ============================================
-- Grant permissions to your user/service principal
-- GRANT USE SCHEMA ON SCHEMA main.db_testing_schema TO `e1350675@u.nus.edu`;
-- GRANT ALL PRIVILEGES ON SCHEMA main.db_testing_schema TO `e1350675@u.nus.edu`;
-- GRANT SELECT, MODIFY ON TABLE main.db_testing_schema.predictions TO `e1350675@u.nus.edu`;

SELECT 'Unity Catalog setup complete!' AS status;
