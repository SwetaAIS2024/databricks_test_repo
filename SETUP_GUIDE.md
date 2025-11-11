# MLOps Stacks Setup Guide - Single User Configuration

## 🎯 Overview
This guide walks you through setting up Databricks MLOps Stacks for a single-user, simplified workflow.

**⚠️ Community Edition Limitations**: This guide includes specific notes for Databricks Community Edition users, which has some feature limitations compared to paid tiers.

---

## 📦 Step 1: Install Databricks CLI

The Databricks CLI is required for bundle operations. You need version **0.212.2 or higher**.

### ✅ Installation for Windows (Recommended Method)

**Download and install the official binary:**

```powershell
# Download the CLI
Invoke-WebRequest -Uri 'https://github.com/databricks/cli/releases/download/v0.232.0/databricks_cli_0.232.0_windows_amd64.zip' -OutFile 'databricks_cli.zip'

# Extract the executable
Expand-Archive -Path 'databricks_cli.zip' -DestinationPath '.' -Force

# Verify installation
.\databricks.exe --version
```

**⚠️ Important**: The old `databricks-cli` PyPI package (v0.18.x) does NOT support bundle commands. Use the official binary from GitHub releases.

### Optional: Add to PATH
To use `databricks` from anywhere, add the directory to your PATH or move `databricks.exe` to a directory already in PATH.

---

## 🔐 Step 2: Authenticate with Databricks Workspace

### 2.1 Generate Personal Access Token

**For Community Edition:**
1. Log into your Databricks Community Edition workspace at `https://community.cloud.databricks.com`
2. Click your **email/profile icon** in the top-right corner
3. Select **User Settings**
4. Go to **Developer** tab → **Access tokens**
5. Click **Generate new token**
6. Give it a name (e.g., "MLOps-CLI") and set lifetime (Community Edition allows max 90 days)
7. **Copy the token immediately** (you won't see it again!)

### 2.2 Configure CLI Authentication

Run this command and follow the prompts:
```powershell
.\databricks.exe configure --token
```

You'll be asked for:
- **Databricks Host**: For Community Edition, use `https://community.cloud.databricks.com`
- **Token**: Paste the personal access token you generated

**Example:**
```
Databricks Host: https://community.cloud.databricks.com
Token: dapi1234567890abcdef...
```

### 2.3 Test Authentication
```powershell
.\databricks.exe workspace list /Users/<your-email>
```
If this lists your workspace folders, authentication is successful!

**⚠️ Community Edition Note**: Some workspace operations may be restricted. If you get permission errors, this is normal for free tier.

---

## 🚀 Step 3: Initialize MLOps Stacks Project

Navigate to your project directory:
```powershell
cd c:\Users\admin\Desktop\sweta\Databricks_test
```

Initialize the MLOps Stacks template:
```powershell
databricks bundle init mlops-stacks
```

### Configuration Prompts:
When prompted, provide:

1. **Project name**: e.g., `my_mlops_project`
2. **Project type**: Choose **"Project_Only"** (simplifies CI/CD setup)
3. **Root directory**: Leave default or specify folder name
4. **Cloud provider**: Choose your Databricks deployment (AWS/Azure/GCP)
5. **Environment setup**: For single-user, you can simplify to just "dev" or "prod"

This creates:
```
my_mlops_project/
├── databricks.yml          # Main bundle configuration
├── resources/              # Job/pipeline definitions
├── src/                    # ML code (feature engineering, training, etc.)
├── tests/                  # Unit tests
└── README.md
```

---

## ⚙️ Step 4: Customize for Single-User Setup

### 4.1 Edit `databricks.yml`
Open the generated `databricks.yml` file and simplify for single workspace:

```yaml
bundle:
  name: my_mlops_project

# Simplify to just one target (dev or prod)
targets:
  dev:
    mode: development
    workspace:
      host: https://your-workspace-url.databricks.com
    
# Comment out or remove staging/prod targets if not needed
#  staging:
#    mode: production
#  prod:
#    mode: production
```

### 4.2 Adjust Compute Resources
In resource definitions (under `resources/` folder), set minimal cluster sizes:
- Use single-node clusters for dev/testing
- Reduce worker count to 1-2 for cost savings
- Use smaller instance types if on free/trial tier

### 4.3 ML Code Structure
Your ML workflow typically includes:
- **Feature Engineering**: Notebooks in `src/feature_engineering/`
- **Model Training**: Scripts in `src/training/`
- **Evaluation**: Code in `src/evaluation/`
- **Deployment**: Inference/serving code

---

## ✅ Step 5: Validate Your Configuration

Before deploying, validate the bundle:
```powershell
databricks bundle validate
```

This checks:
- `databricks.yml` syntax
- Resource definitions
- File paths and references
- Authentication

Fix any errors reported before proceeding.

---

## 🚢 Step 6: Deploy to Databricks Workspace

Deploy your bundle to the workspace:
```powershell
databricks bundle deploy -t dev
```

This will:
- Upload notebooks/scripts to workspace
- Create jobs defined in resources
- Set up necessary configurations
- Create folders in your workspace

Check the Databricks UI to see created resources:
- Go to **Workflows** to see jobs
- Check **Workspace** for uploaded notebooks

---

## ▶️ Step 7: Run Your Workflow

### 7.1 List Available Jobs
```powershell
databricks bundle run -t dev --list
```

### 7.2 Run a Specific Job
```powershell
databricks bundle run -t dev <job-name>
```

Replace `<job-name>` with actual job name (e.g., `model_training_job`)

### 7.3 Monitor Execution
- View logs in terminal output
- Check Databricks UI under **Workflows** → **Runs** for detailed logs
- Monitor cluster usage and costs

---

## 🤖 Step 8: Model Deployment (Simplified)

### Option A: MLflow Model Registry (Recommended)
In your training notebook/script:
```python
import mlflow

# After training your model
mlflow.sklearn.log_model(model, "model")
mlflow.register_model(f"runs:/{run_id}/model", "my_model")
```

### Option B: Batch Inference
Create a job that:
1. Loads the saved model from registry
2. Processes batch data
3. Writes predictions to storage/tables

### Option C: Model Serving (if available)
If your Databricks tier supports it:
1. Go to **Machine Learning** → **Models**
2. Select your model
3. Click **Serve model**
4. Configure endpoint and deploy

**Note**: Free/Community editions may not support real-time serving.

---

## 🔄 Step 9: Version Control with Git

Initialize Git repository (if not done):
```powershell
git init
git add .
git commit -m "Initial MLOps Stacks setup"
```

Create a remote repository (GitHub/GitLab/Azure DevOps) and push:
```powershell
git remote add origin <your-repo-url>
git push -u origin main
```

### Workflow:
1. Make changes to code locally
2. Test with `databricks bundle validate`
3. Deploy with `databricks bundle deploy -t dev`
4. Commit and push changes to Git

---

## 🎯 Single-User Simplifications

### What to Skip/Simplify:
- ✂️ **Multiple environments**: Use just "dev" or treat "dev" as "prod"
- ✂️ **CI/CD pipelines**: Manual deployment via CLI is fine initially
- ✂️ **Service principals**: Use personal access token
- ✂️ **Multiple workspaces**: Single workspace for all work
- ✂️ **Real-time serving**: Focus on batch inference if free tier

### What to Keep:
- ✅ **Version control**: Always use Git
- ✅ **MLflow tracking**: Built into Databricks
- ✅ **Testing**: Add unit tests in `tests/` folder
- ✅ **Modular code**: Keep clean separation of concerns
- ✅ **Documentation**: Comment your code and configs

---

## 🛠️ Useful Commands Reference

### Bundle Operations
```powershell
# Validate configuration
databricks bundle validate

# Deploy to target environment
databricks bundle deploy -t dev

# Run a job
databricks bundle run -t dev <job-name>

# Destroy deployed resources
databricks bundle destroy -t dev
```

### Workspace Operations
```powershell
# List workspace contents
databricks workspace list /Users/<your-email>

# Export a notebook
databricks workspace export /path/to/notebook -f SOURCE

# Upload a file
databricks workspace import /path/to/notebook --file local-file.py
```

### Jobs Operations
```powershell
# List all jobs
databricks jobs list

# Get job details
databricks jobs get --job-id <id>

# Run a job now
databricks jobs run-now --job-id <id>
```

---

## ⚠️ Common Issues & Solutions

### Issue 1: Authentication fails
**Solution**: Regenerate token and run `.\databricks.exe configure --token` again

### Issue 2: Bundle validation errors
**Solution**: Check `databricks.yml` syntax, ensure all file paths are correct

### Issue 3: Quota exceeded (Community Edition)
**Solution**: 
- **Community Edition has strict limits**: 1 cluster at a time, limited compute
- Reduce cluster sizes to minimum (1 worker or single-node)
- Always terminate clusters after runs
- Clean up unused jobs/clusters regularly
- Use `Standard_DS3_v2` (Azure) or `i3.xlarge` (AWS) instance types

### Issue 4: Model Registry not available
**Solution**: 
- **Community Edition does NOT support Model Registry**
- Alternative: Save models to DBFS (`/FileStore/models/`)
- Use MLflow tracking for experiment logging (this IS available)
- Example: `mlflow.sklearn.save_model(model, "/dbfs/FileStore/models/my_model")`

### Issue 5: Model Serving not available
**Solution**: 
- **Community Edition does NOT support real-time model serving endpoints**
- Use batch inference instead via scheduled jobs
- Load model from DBFS and score in batch notebooks

### Issue 6: Unity Catalog not available
**Solution**: 
- **Community Edition does NOT support Unity Catalog**
- Use traditional Hive metastore for tables
- Store data in DBFS or mount cloud storage

### Issue 7: Import errors in notebooks
**Solution**: Install required packages in cluster configuration or notebook cells

### Issue 8: "databricks bundle init" not working
**Solution**: 
- **MLOps Stacks may have limited support on Community Edition**
- Consider manually creating project structure
- Focus on core ML workflow (notebooks, jobs) without full bundle deployment

### Issue 9: Workspace permissions errors
**Solution**: Community Edition has single-user workspace; some admin operations restricted

### Issue 10: Job orchestration limitations
**Solution**: Community Edition allows basic jobs but with limitations on concurrency and advanced features

---

## 📚 Additional Resources

- [Databricks MLOps Stacks GitHub](https://github.com/databricks/mlops-stacks)
- [Databricks Bundle Documentation](https://docs.databricks.com/dev-tools/bundles/)
- [MLflow Documentation](https://mlflow.org/docs/latest/index.html)
- [Databricks CLI Reference](https://docs.databricks.com/dev-tools/cli/)

---

## 🆓 Community Edition Specific Considerations

### What's Available in Community Edition:
- ✅ **Notebooks** (Python, SQL, Scala, R)
- ✅ **Jobs** (basic scheduling and orchestration)
- ✅ **MLflow Tracking** (experiment logging)
- ✅ **DBFS** (Databricks File System for storage)
- ✅ **Single cluster** (one at a time)
- ✅ **Basic compute** (limited instance types)
- ✅ **SQL queries** and basic analytics
- ✅ **Databricks CLI** (basic operations)

### What's NOT Available in Community Edition:
- ❌ **Model Registry** (managed model versioning)
- ❌ **Model Serving** (real-time endpoints)
- ❌ **Unity Catalog** (unified governance)
- ❌ **Delta Live Tables** (managed ETL pipelines)
- ❌ **Multiple clusters** simultaneously
- ❌ **Advanced compute** options (GPUs, large instances)
- ❌ **Repos** (Git integration in workspace)
- ❌ **Service principals** (use personal tokens only)
- ❌ **Advanced job features** (task dependencies, etc.)
- ❌ **Workspace sharing** (multi-user collaboration)

### Recommended Workflow for Community Edition:

**Instead of full MLOps Stacks, use a simplified approach:**

1. **Version Control**: Use local Git repository + GitHub/GitLab
2. **Model Storage**: Save to DBFS (`/FileStore/models/`)
3. **Experiment Tracking**: Use MLflow tracking (built-in)
4. **Deployment**: Batch inference jobs instead of serving
5. **Orchestration**: Simple scheduled jobs via UI or CLI
6. **Monitoring**: Manual checks + notebook dashboards

### Modified Step 3 for Community Edition:

**Instead of `databricks bundle init mlops-stacks`, create a simple structure:**

```powershell
# Create project structure manually
mkdir notebooks
mkdir models
mkdir data
mkdir scripts

# Create a simple config file
New-Item -Path "project_config.yml" -ItemType File
```

**Sample project structure:**
```
Databricks_test/
├── notebooks/
│   ├── 01_data_preparation.py
│   ├── 02_feature_engineering.py
│   ├── 03_model_training.py
│   └── 04_batch_inference.py
├── models/                    # Local model definitions
├── data/                      # Sample data
├── scripts/                   # Utility scripts
└── project_config.yml         # Simple configuration
```

### Uploading to Community Edition Workspace:

```powershell
# Upload a notebook
.\databricks.exe workspace import notebooks/01_data_preparation.py /Users/<your-email>/01_data_preparation.py --language PYTHON

# Upload all notebooks
Get-ChildItem notebooks/*.py | ForEach-Object {
    .\databricks.exe workspace import $_.FullName /Users/<your-email>/$($_.Name) --language PYTHON
}
```

### Creating Jobs via CLI (Community Edition):

```powershell
# Create a simple training job (you'll need to create a JSON config first)
.\databricks.exe jobs create --json-file job_config.json
```

**Sample job_config.json:**
```json
{
  "name": "Model Training Job",
  "tasks": [{
    "task_key": "train_model",
    "notebook_task": {
      "notebook_path": "/Users/<your-email>/03_model_training",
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

### Alternative: Use Databricks UI Directly

For Community Edition, it's often **easier to use the web UI** for:
- Creating and running notebooks
- Setting up jobs
- Monitoring execution
- Managing files in DBFS

**The CLI is still useful for:**
- Uploading/downloading notebooks
- Automating repetitive tasks
- Version control synchronization

---

## 🚀 Next Steps

Once comfortable with basics:
1. Add unit tests for your ML code
2. Implement data quality checks
3. Add model monitoring/drift detection
4. Set up simple CI/CD with GitHub Actions
5. Expand to separate dev/staging/prod environments
6. Consider infrastructure as code for clusters
7. Implement automated retraining pipelines

---

**Happy MLOps-ing! 🎉**
