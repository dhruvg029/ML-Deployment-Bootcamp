# Network Security Project

An end-to-end ML project with deployment for practice.

## Workflow

`Data Ingestion >  Data Validation > Data Transformation > Model Training > Model Evaluation > Model Deployment` 

### Specific steps to consider

- **Exception:** To raise the errors in a specific format, using NetworkSecurityException.
- **Logging:** Log all the outputs in the logging folder with specific timestamp.
- **Utils:** Folder for keeping common functions

### General steps to follow

- Update the `constant.training_pipeline.__init___.py` file for variables.
- Update the `config_entity.py` and `artifact_entity.py` files in the "entity" folder.
- Update your components folder (stage by stage) using your configuration and artifacts.
- Save the outputs of every component in the `Artifacts` folder.
- Update the `main.py` file and run the command `python main.py` in the terminal.

#### Data Ingestion

- Connection with a MongoDB client: Used `push_data.py` script for connection with Atlas.
- Used data from the MongoDB cluster itself to perform this step and create artifact.

#### Data Validation

- `data_schema.schema.yaml`: For validating the columns and their datatypes
- **Checking Data Drift:** To check for any drift using the KS_2Samp function.
- Created "training" and "testing" datasets.

#### Data Transformation

- Performed KNN Imputation for handling missing values.
- Converted data into .npy files for model training.

#### Model Training and Evaluation

- Performed hyperparemter tuning with different classifiers and saved the best model in .pkl file.
- Used MLFlow to track the experiments and log the metrics with the best model.
- Created a training pipeline `pipeline.training_pipeline.py` to make it more modular. 

#### Model Deployment 

- Run command `uvicorn app:app --reload` with FastAPI `app.py` to predict on a test dataset.
- Create IAM User, EC2 instance, and S3 Bucket in AWS console.
- Perform GitHub Actions and create Docker image with deployment on EC2.

## Required commands and keys for deployment

### For GitHub Secrets: 
1) `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` can be achieved from generate access keys through IAM user.
2) `AWS_ECR_LOGIN_URI` and `ECR_REPOSITORY_NAME` can be achieved by creating a new repo in the ECR environment.
3) `AWS_REGION` = us-east-1 by default but you can set whatever region you are working in.

### For Docker Setup In EC2

#### Optional commands: 
`sudo apt-get update -y` >> `sudo apt-get upgrade`

#### Required commands:

1) Run these commands after connecting with EC2 CLI: `curl -fsSL https://get.docker.com -o get-docker.sh` >> `sudo sh get-docker.sh` >> `sudo usermod -aG docker ubuntu` >> `newgrp docker`

2) Create a runner in GitHub through `Repo settings > Actions > Runners`. Follow the steps mentioned and run those commands in the EC2 CLI to connect with the GitHub repo and achieve deployment through GitHub Actions.