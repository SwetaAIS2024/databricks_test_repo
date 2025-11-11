# 🎉 MLOps Stack Setup - COMPLETE!

## ✅ Setup Summary

**Date**: November 11, 2025  
**Project**: databricks_mlop_testing  
**Status**: Successfully Initialized ✅

---

## 🔧 What Was Installed & Configured

### 1. **Databricks CLI v0.236.0**
- ✅ Downloaded and installed
- ✅ Located at: `.\databricks.exe`
- ✅ Authenticated with workspace

### 2. **Workspace Configuration**
- **URL**: `https://dbc-8c7b598d-3d39.cloud.databricks.com`
- **User**: Sweta Pattnaik (e1350675@u.nus.edu)
- **Access**: Admin privileges
- **Auth Status**: ✅ Valid

### 3. **MLOps Stack Project**
- **Project Name**: `databricks_mlop_testing`
- **Location**: `./databricks_mlop_testing/databricks_mlop_testing/`
- **Cloud**: AWS
- **CI/CD**: GitHub Actions
- **Unity Catalog**: Enabled
- **Feature Store**: Enabled

---

## 📁 Project Structure Created

```
databricks_mlop_testing/
├── .github/                              # GitHub Actions CI/CD workflows
├── databricks_mlop_testing/              # Main ML project code
│   ├── databricks.yml                    # Bundle configuration
│   ├── requirements.txt                  # Python dependencies
│   ├── feature_engineering/              # Feature engineering code
│   │   ├── features/                     # Feature modules
│   │   └── notebooks/                    # Feature notebooks
│   ├── training/                         # Model training notebooks
│   ├── validation/                       # Model validation
│   ├── deployment/                       # Deployment & inference
│   │   ├── batch_inference/              
│   │   └── model_deployment/             
│   ├── monitoring/                       # Model monitoring
│   ├── tests/                            # Unit tests
│   └── resources/                        # ML resource configs
│       ├── model-workflow-resource.yml
│       ├── batch-inference-workflow-resource.yml
│       ├── feature-engineering-workflow-resource.yml
│       ├── ml-artifacts-resource.yml
│       └── monitoring-resource.yml
├── docs/                                 # Documentation
└── README.md                             # Project README
```

---

## 🎯 Your Configuration Details

### Environments & Catalogs
| Environment | Branch | Unity Catalog |
|------------|--------|---------------|
| **Staging** | `db_testing_main_staging_branch` | `db_testing_staing_UC_resources` |
| **Production** | `db_testing_release_branch` | `db_testing_prod_UC_resources` |
| **Testing** | - | `db_testing_int_UC_resources` |

### Tables & Schema
- **Schema**: `db_testing_schema`
- **Inference Table**: `db.inference.table`

### Permissions
- **Read Access Group**: Linked to workspace folder 1066969800395151
- **Model Execute Group**: Linked to workspace folder 1066969800395151

---

## 🚀 Next Steps - Getting Started

### Step 1: Navigate to Project Directory
```powershell
cd databricks_mlop_testing\databricks_mlop_testing
```

### Step 2: Set Up Unity Catalog Resources

**⚠️ IMPORTANT**: Before deploying, you need to create these Unity Catalog resources in your Databricks workspace:

#### Create Catalogs (via Databricks UI):
1. Go to: https://dbc-8c7b598d-3d39.cloud.databricks.com
2. Navigate to **Data** → **Create Catalog**
3. Create these catalogs:
   - `db_testing_staing_UC_resources` (for staging)
   - `db_testing_prod_UC_resources` (for production)
   - `db_testing_int_UC_resources` (for testing)

#### Create Schema:
1. Within each catalog, create schema: `db_testing_schema`
2. Grant appropriate permissions to your service principal/user

#### Create Inference Table:
```sql
-- Run in Databricks SQL Editor
CREATE TABLE db.inference.table (
    -- Add your columns here
    prediction_id BIGINT,
    timestamp TIMESTAMP,
    features STRUCT<...>,
    prediction DOUBLE
);
```

### Step 3: Install Python Dependencies
```powershell
# From project directory: databricks_mlop_testing\databricks_mlop_testing
pip install -r requirements.txt
pip install -r ..\test-requirements.txt
```

### Step 4: Configure Development Environment
```powershell
# Validate your bundle configuration
..\..\databricks.exe bundle validate

# Deploy to development (staging) workspace
..\..\databricks.exe bundle deploy -t dev
```

### Step 5: Customize ML Code

#### A. Implement Feature Engineering
Edit `feature_engineering/features/` modules:
- Implement your feature computation logic
- Update `compute_features_fn()` method
- Add unit tests in `tests/feature_engineering/`

#### B. Update Training Code
Edit `training/` notebooks:
- Configure input data paths
- Adjust model parameters
- Update evaluation metrics

#### C. Configure Resource Workflows
Update files in `resources/`:
- `feature-engineering-workflow-resource.yml`: Feature job config
- `model-workflow-resource.yml`: Training job config
- `batch-inference-workflow-resource.yml`: Inference job config

---

## 🔄 Development Workflow

### Local Development → Deploy → Test

```powershell
# 1. Make changes to code locally
# (Edit files in feature_engineering/, training/, etc.)

# 2. Run unit tests locally
cd databricks_mlop_testing\databricks_mlop_testing
pytest tests/

# 3. Validate bundle configuration
..\..\databricks.exe bundle validate

# 4. Deploy to workspace
..\..\databricks.exe bundle deploy -t dev

# 5. Run a specific job
..\..\databricks.exe bundle run -t dev <job-name>

# 6. Monitor in UI
# Open: https://dbc-8c7b598d-3d39.cloud.databricks.com
# Go to: Workflows → View job runs
```

### Common Commands

```powershell
# Navigate to project root (where databricks.yml is)
cd c:\Users\admin\Desktop\sweta\Databricks_test\databricks_mlop_testing\databricks_mlop_testing

# Validate configuration
..\..\databricks.exe bundle validate

# Deploy to dev/staging
..\..\databricks.exe bundle deploy -t dev

# List available jobs to run
..\..\databricks.exe bundle run -t dev --list

# Run feature engineering job
..\..\databricks.exe bundle run -t dev write_feature_table_job

# Run model training job
..\..\databricks.exe bundle run -t dev model_training_job

# Check job status in UI
# https://dbc-8c7b598d-3d39.cloud.databricks.com → Workflows
```

---

## 🧪 Testing Your Setup

### 1. Unit Tests (Local)
```powershell
cd databricks_mlop_testing\databricks_mlop_testing
pytest tests/feature_engineering/
pytest tests/
```

### 2. Integration Tests (Databricks)
The project includes automated integration tests that run on Databricks:
- Check `.github/workflows/databricks_mlop_testing-run-tests.yml`
- These run automatically on Git push (if CI/CD is configured)

### 3. Manual Testing
```powershell
# Deploy to dev
..\..\databricks.exe bundle deploy -t dev

# Run feature engineering
..\..\databricks.exe bundle run -t dev write_feature_table_job

# Check Feature Store tables in UI
# Data → Feature Store → View tables

# Run training
..\..\databricks.exe bundle run -t dev model_training_job

# Check MLflow experiments
# Machine Learning → Experiments
```

---

## 📊 Example: NYC Taxi Fare Prediction

The project comes with an example ML pipeline for predicting NYC taxi fares:

### What It Does:
1. **Feature Engineering**: Computes features from taxi trip data
2. **Training**: Trains a regression model using Feature Store
3. **Validation**: Validates model performance
4. **Deployment**: Deploys model to Model Registry
5. **Batch Inference**: Runs scheduled predictions
6. **Monitoring**: Tracks model performance

### Files to Explore:
- `feature_engineering/notebooks/GenerateAndWriteFeatures.py`
- `training/notebooks/Train.py`
- `deployment/batch_inference/notebooks/BatchInference.py`

---

## 🔐 CI/CD with GitHub Actions

Your project includes GitHub Actions workflows in `.github/workflows/`:

### Workflows Created:
1. **databricks_mlop_testing-run-tests.yml**: Run tests on PR
2. **databricks_mlop_testing-bundle-cicd-staging.yml**: Deploy to staging
3. **databricks_mlop_testing-bundle-cicd-prod.yml**: Deploy to production

### To Enable CI/CD:

1. **Push to GitHub**:
```powershell
cd c:\Users\admin\Desktop\sweta\Databricks_test\databricks_mlop_testing
git init
git add .
git commit -m "Initial MLOps Stack setup"
git remote add origin https://github.com/SwetaAIS2024/<your-repo-name>.git
git push -u origin main
```

2. **Set GitHub Secrets**:
Go to GitHub repo → Settings → Secrets and variables → Actions

Add these secrets:
- `STAGING_WORKSPACE_TOKEN`: Databricks token for staging
- `PROD_WORKSPACE_TOKEN`: Databricks token for production

3. **Configure Branch Protection**:
- Protect `db_testing_main_staging_branch` (staging)
- Protect `db_testing_release_branch` (production)

---

## ⚠️ Important Notes & Prerequisites

### Unity Catalog Requirements
Before running any jobs, ensure:
- ✅ Catalogs exist: `db_testing_staing_UC_resources`, `db_testing_prod_UC_resources`, `db_testing_int_UC_resources`
- ✅ Schema exists: `db_testing_schema` in each catalog
- ✅ Inference table exists: `db.inference.table`
- ✅ Permissions granted: USE_CATALOG, USE_SCHEMA, MODIFY, CREATE_MODEL, CREATE_TABLE

### Cluster Permissions
- ✅ You have cluster creation privileges (confirmed)
- ✅ Choose appropriate cluster sizes for your workload

### Data Access
- Update input data paths in workflow configs
- Ensure your tables/datasets are accessible in the workspace

---

## 📚 Documentation & Resources

### Project Documentation
- **Main README**: `databricks_mlop_testing/databricks_mlop_testing/README.md`
- **Resources README**: `databricks_mlop_testing/databricks_mlop_testing/resources/README.md`
- **Parent README**: `databricks_mlop_testing/README.md`

### Databricks Resources
- [MLOps Stacks GitHub](https://github.com/databricks/mlops-stacks)
- [Databricks Asset Bundles](https://docs.databricks.com/dev-tools/bundles/)
- [Feature Store Documentation](https://docs.databricks.com/machine-learning/feature-store/)
- [Unity Catalog Guide](https://docs.databricks.com/data-governance/unity-catalog/)

### Your Workspace
- **Workspace URL**: https://dbc-8c7b598d-3d39.cloud.databricks.com
- **Workflows**: https://dbc-8c7b598d-3d39.cloud.databricks.com/#job/list
- **Feature Store**: https://dbc-8c7b598d-3d39.cloud.databricks.com/#feature-store
- **MLflow**: https://dbc-8c7b598d-3d39.cloud.databricks.com/#mlflow

---

## 🐛 Troubleshooting

### Bundle Validation Fails
```powershell
# Check databricks.yml syntax
..\..\databricks.exe bundle validate

# Common issues:
# - Missing Unity Catalog resources
# - Incorrect paths in resource configs
# - Invalid YAML syntax
```

### Deployment Fails
```powershell
# Verify authentication
..\..\databricks.exe auth profiles

# Re-authenticate if needed
..\..\databricks.exe configure --token
```

### Job Fails
1. Check logs in Databricks UI (Workflows → Select job → View run)
2. Verify cluster has required libraries
3. Check data paths and permissions
4. Review Unity Catalog access

### Unity Catalog Errors
- Ensure catalogs, schemas, and tables exist
- Verify permissions (USE_CATALOG, USE_SCHEMA, etc.)
- Check service principal access if using CI/CD

---

## 🎓 Learning Path

### Phase 1: Understand the Example (Week 1)
1. Read through the example notebooks
2. Understand the NYC taxi fare prediction pipeline
3. Run the example end-to-end in your workspace

### Phase 2: Customize for Your Use Case (Week 2-3)
1. Identify your ML problem and data sources
2. Implement custom feature engineering modules
3. Update training notebook with your model
4. Configure batch inference for your use case

### Phase 3: Production Deployment (Week 4+)
1. Set up CI/CD with GitHub Actions
2. Configure staging and production environments
3. Implement monitoring and alerting
4. Set up scheduled retraining

---

## ✅ Success Criteria Checklist

Before considering setup complete, verify:

- [ ] Unity Catalog resources created (catalogs, schemas, tables)
- [ ] Bundle validates without errors
- [ ] Successfully deployed to dev workspace
- [ ] Feature engineering job runs successfully
- [ ] Model training job completes
- [ ] Model registers in Unity Catalog
- [ ] Batch inference job produces predictions
- [ ] CI/CD workflows configured in GitHub
- [ ] Documentation updated for your use case

---

## 🆘 Getting Help

- **Databricks Community**: https://community.databricks.com/
- **MLOps Stacks Issues**: https://github.com/databricks/mlops-stacks/issues
- **Databricks Documentation**: https://docs.databricks.com/

---

**Congratulations! Your MLOps Stack is ready for development! 🚀**

Next step: Navigate to the project directory and start customizing for your ML use case.

```powershell
cd databricks_mlop_testing\databricks_mlop_testing
code .  # Open in VS Code
```
