## MLFLOW On AWS

### MLFlow on AWS Setup:

Steps to follow:
1. Login to AWS console.
2. Create IAM user with Administrator Access
3. Export the credentials in your AWS CLI by running "aws configure"
4. Create an s3 bucket
5. Create EC2 machine (Ubuntu) and add security groups 5000 port
---

Run the following command on EC2 machine
```bash
sudo apt update
sudo apt install python3-pip
sudo apt install pipenv
sudo apt install virtualenv

mkdir mlflow
cd mlflow

pipenv install mlflow
pipenv install awscli
pipenv install boto3
pipenv shell

## Then set aws credentials
aws configure

## Finally 
mlflow server -h 0.0.0.0 --default-artifact-root s3://mlflow-tracking-user

## open Public IPv4 DNS to the port 5000

## set uri in your local terminal and in your code 
export MLFLOW_TRACKING_URI = http://ec2-54-89-161-126.compute-1.amazonaws.com:5000/
