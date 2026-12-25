# End to End Machine Learning Project: AWS / Azure

An end-to-end ML project with deployment on AWS and Azure for practice.

## Workflow

`Data Ingestion >  Data Validation > Data Transformation > Model Training > Model Evaluation > Model Deployment` 

### Specific steps to consider

- **Exception:** To raise the errors in a specific format, using NetworkSecurityException.
- **Logging:** Log all the outputs in the logging folder with specific timestamp.
- **Utils:** Folder for keeping common functions

## Required commands and keys for deployment

### For GitHub Secrets: 
1) `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` can be achieved from generate access keys through IAM user.
2) `AWS_ECR_LOGIN_URI` and `ECR_REPOSITORY_NAME` can be achieved by creating a new repo in the ECR environment.
3) `AWS_REGION` = us-east-1 by default but you can set whatever region you are working in.

### For Docker Setup In EC2

#### Optional commands: 
1) `sudo apt-get update -y` 
2) `sudo apt-get upgrade`

#### Required commands:

1) Run these commands after connecting with EC2 CLI: `curl -fsSL https://get.docker.com -o get-docker.sh` >> `sudo sh get-docker.sh` >> `sudo usermod -aG docker ubuntu` >> `newgrp docker`

2) Create a runner in GitHub through `Repo settings > Actions > Runners`. Follow the steps mentioned and run those commands in the EC2 CLI to connect with the GitHub repo and achieve deployment through GitHub Actions.

### Azure: Run from terminal

#### Build Docker Image

1) `docker build -t <registry_name_azure_url>/<application_name>:latest .`
2) `docker login <registry_name_azure_url>`
3) `docker push <registry_name_azure_url>/<application_name>:latest`
