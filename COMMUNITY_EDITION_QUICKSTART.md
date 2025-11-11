# 🚀 Databricks Community Edition - Quick Start Guide

## ✅ Current Setup Status

- ✅ **Databricks CLI v0.232.0** installed at `.\databricks.exe`
- ✅ **Python 3.12.7** available
- ✅ **Git 2.46.0** installed

---

## 🔐 Step 1: Authenticate (Do This First!)

```powershell
# Configure authentication
.\databricks.exe configure --token
```

**When prompted:**
- **Host**: `https://community.cloud.databricks.com`
- **Token**: Generate from Community Cloud → User Settings → Developer → Access Tokens

**Test authentication:**
```powershell
.\databricks.exe workspace list /Users
```

---

## 📝 Step 2: Create Your First ML Project

### Option A: Simple Manual Setup (Recommended for Community Edition)

```powershell
# Create project structure
mkdir notebooks, models, data, scripts

# Create sample training notebook
New-Item -Path "notebooks/train_model.py" -ItemType File
```

### Option B: Try MLOps Stacks (May have limitations)

```powershell
# Attempt to initialize (may not fully work on Community Edition)
.\databricks.exe bundle init mlops-stacks
```

**⚠️ Warning**: Full MLOps Stacks may require features not available in Community Edition. Use simplified approach instead.

---

## 📤 Step 3: Upload Notebooks to Workspace

```powershell
# Upload a single notebook
.\databricks.exe workspace import notebooks/train_model.py /Users/<your-email>/train_model.py --language PYTHON

# Upload all notebooks at once
Get-ChildItem notebooks/*.py | ForEach-Object {
    .\databricks.exe workspace import $_.FullName "/Users/<your-email>/$($_.Name)" --language PYTHON
}
```

---

## 🎯 Step 4: Create and Run a Job

### Via UI (Easiest for Community Edition):
1. Go to https://community.cloud.databricks.com
2. Click **Workflows** in left sidebar
3. Click **Create Job**
4. Configure:
   - **Task name**: model_training
   - **Type**: Notebook
   - **Path**: Select your uploaded notebook
   - **Cluster**: Create new cluster (single-node, smallest instance)
5. Click **Run now**

### Via CLI (Advanced):

Create `job_config.json`:
```json
{
  "name": "ML Training Job",
  "tasks": [{
    "task_key": "train",
    "notebook_task": {
      "notebook_path": "/Users/<your-email>/train_model",
      "source": "WORKSPACE"
    },
    "new_cluster": {
      "spark_version": "13.3.x-scala2.12",
      "node_type_id": "i3.xlarge",
      "num_workers": 0
    }
  }]
}
```

```powershell
# Create job
.\databricks.exe jobs create --json-file job_config.json

# List jobs
.\databricks.exe jobs list

# Run job (use job ID from list)
.\databricks.exe jobs run-now --job-id <JOB_ID>
```

---

## 💾 Step 5: Save and Load Models

### Save Model to DBFS (Community Edition Compatible)

```python
# In your training notebook
import mlflow
import mlflow.sklearn
from sklearn.ensemble import RandomForestClassifier

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save to DBFS (accessible in Community Edition)
mlflow.sklearn.save_model(model, "/dbfs/FileStore/models/my_model")

# Or use MLflow tracking (also available)
with mlflow.start_run():
    mlflow.sklearn.log_model(model, "model")
    mlflow.log_metric("accuracy", accuracy_score)
```

### Load Model for Inference

```python
# In inference notebook
import mlflow.sklearn

# Load from DBFS
model = mlflow.sklearn.load_model("/dbfs/FileStore/models/my_model")

# Make predictions
predictions = model.predict(new_data)
```

---

## 🔄 Step 6: Version Control Workflow

```powershell
# Initialize Git (if not already done)
git init
git add .
git commit -m "Initial ML project setup"

# Connect to remote repository
git remote add origin https://github.com/yourusername/your-repo.git
git push -u origin main

# Daily workflow
# 1. Make changes locally
# 2. Test in Databricks
# 3. Commit and push
git add .
git commit -m "Updated model training logic"
git push

# 4. Upload to Databricks
.\databricks.exe workspace import notebooks/train_model.py /Users/<your-email>/train_model.py --language PYTHON --overwrite
```

---

## 📊 Step 7: Track Experiments with MLflow

```python
# In your training notebook
import mlflow

# Enable autologging (easiest way)
mlflow.autolog()

# Or manual tracking
with mlflow.start_run(run_name="random_forest_v1"):
    # Your training code
    model.fit(X_train, y_train)
    
    # Log parameters
    mlflow.log_param("n_estimators", 100)
    mlflow.log_param("max_depth", 10)
    
    # Log metrics
    mlflow.log_metric("train_accuracy", train_acc)
    mlflow.log_metric("test_accuracy", test_acc)
    
    # Log model
    mlflow.sklearn.log_model(model, "model")

# View experiments in Databricks UI: Experiments tab
```

---

## 🛠️ Useful CLI Commands Reference

### Workspace Operations
```powershell
# List workspace contents
.\databricks.exe workspace list /Users/<your-email>

# Download a notebook
.\databricks.exe workspace export /Users/<your-email>/notebook.py ./notebook.py

# Delete a notebook
.\databricks.exe workspace delete /Users/<your-email>/old_notebook.py
```

### Cluster Operations
```powershell
# List clusters
.\databricks.exe clusters list

# Get cluster details
.\databricks.exe clusters get --cluster-id <CLUSTER_ID>

# Start a cluster
.\databricks.exe clusters start --cluster-id <CLUSTER_ID>

# Terminate a cluster (important for Community Edition limits!)
.\databricks.exe clusters delete --cluster-id <CLUSTER_ID>
```

### DBFS Operations
```powershell
# List files in DBFS
.\databricks.exe fs ls dbfs:/FileStore/

# Upload file to DBFS
.\databricks.exe fs cp ./local_file.csv dbfs:/FileStore/data/file.csv

# Download from DBFS
.\databricks.exe fs cp dbfs:/FileStore/models/model.pkl ./model.pkl

# Create directory
.\databricks.exe fs mkdirs dbfs:/FileStore/my_project/
```

### Job Operations
```powershell
# List all jobs
.\databricks.exe jobs list

# Get job details
.\databricks.exe jobs get --job-id <JOB_ID>

# Run a job now
.\databricks.exe jobs run-now --job-id <JOB_ID>

# Get run status
.\databricks.exe runs get --run-id <RUN_ID>

# Cancel a run
.\databricks.exe runs cancel --run-id <RUN_ID>
```

---

## 💡 Community Edition Best Practices

### 1. **Always Terminate Clusters**
```powershell
# After each session, terminate your cluster
.\databricks.exe clusters list
.\databricks.exe clusters delete --cluster-id <CLUSTER_ID>
```

### 2. **Use Single-Node Clusters**
- Set `num_workers: 0` in cluster configs
- Reduces costs and complies with free tier limits

### 3. **Leverage MLflow Tracking**
- Available in Community Edition
- Great for experiment tracking
- View in UI under "Experiments" tab

### 4. **Store Data Efficiently**
- Use DBFS for small datasets (`/FileStore/`)
- For larger data, use mounted cloud storage

### 5. **Batch Processing Over Streaming**
- Community Edition is better suited for batch workloads
- Schedule jobs during off-peak hours if needed

### 6. **Keep Code in Git**
- Don't rely solely on workspace notebooks
- Maintain local Git repository
- Regular sync: Local → Git → Databricks

### 7. **Simple Job Orchestration**
- Use basic scheduled jobs (cron-like)
- Avoid complex DAGs (not fully supported)
- Consider manual triggering for development

---

## 🚨 Common Community Edition Limitations

| Feature | Available? | Alternative |
|---------|-----------|-------------|
| Model Registry | ❌ No | Save to DBFS + versioning in Git |
| Model Serving | ❌ No | Batch inference via scheduled jobs |
| Unity Catalog | ❌ No | Use Hive metastore |
| Delta Live Tables | ❌ No | Regular Delta tables + jobs |
| Git Integration (Repos) | ❌ No | Local Git + CLI sync |
| Multiple Clusters | ❌ No | One cluster at a time |
| GPU Instances | ❌ No | CPU instances only |
| Advanced Jobs | ⚠️ Limited | Basic jobs work fine |

---

## 🎓 Sample ML Workflow for Community Edition

### Complete End-to-End Example

**1. Create notebooks locally:**

`notebooks/01_data_prep.py`:
```python
# Databricks notebook source
import pandas as pd
from sklearn.datasets import load_iris

# Load data
iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['target'] = iris.target

# Save to DBFS
df.to_csv('/dbfs/FileStore/data/iris.csv', index=False)
print("Data prepared and saved!")
```

`notebooks/02_train.py`:
```python
# Databricks notebook source
import pandas as pd
import mlflow
import mlflow.sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load data
df = pd.read_csv('/dbfs/FileStore/data/iris.csv')
X = df.drop('target', axis=1)
y = df['target']

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train with MLflow
with mlflow.start_run():
    model = RandomForestClassifier(n_estimators=100)
    model.fit(X_train, y_train)
    
    # Evaluate
    acc = accuracy_score(y_test, model.predict(X_test))
    mlflow.log_metric("accuracy", acc)
    
    # Save model
    mlflow.sklearn.save_model(model, "/dbfs/FileStore/models/iris_model")
    
print(f"Model trained! Accuracy: {acc:.3f}")
```

**2. Upload to Databricks:**
```powershell
.\databricks.exe workspace import notebooks/01_data_prep.py /Users/<your-email>/01_data_prep.py --language PYTHON
.\databricks.exe workspace import notebooks/02_train.py /Users/<your-email>/02_train.py --language PYTHON
```

**3. Run via UI or CLI:**
- Open notebooks in Databricks UI
- Attach to a cluster
- Run cells sequentially

**4. Check results:**
- View MLflow experiments in UI
- Check saved model in DBFS

---

## 🎯 Next Steps

1. ✅ Authenticate CLI with Community Edition
2. ✅ Create your first notebook locally
3. ✅ Upload to Databricks workspace
4. ✅ Run and iterate
5. ✅ Track experiments with MLflow
6. ✅ Save models to DBFS
7. ✅ Create scheduled jobs for automation

---

## 📚 Helpful Resources

- [Databricks Community Edition](https://community.cloud.databricks.com)
- [Databricks CLI Documentation](https://docs.databricks.com/dev-tools/cli/)
- [MLflow Documentation](https://mlflow.org/docs/latest/index.html)
- [Databricks Community Forums](https://community.databricks.com/)

---

**Remember**: Community Edition is perfect for learning and small projects. For production ML workloads, consider upgrading to a paid tier with Model Registry, serving, and advanced features.

Happy Learning! 🎉
