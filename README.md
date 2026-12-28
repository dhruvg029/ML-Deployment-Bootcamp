# 🎰 ML Deployment Repertoire
*A curated ledger of MLOPs concepts, frameworks, and cloud terminologies in data science and AI.*
<div align="center">
  <img width="637" height="356" alt="image" src="https://github.com/user-attachments/assets/c2d82dfa-2f13-49c8-9d6f-b83c6aec81a5" />
</div>

<div align="center">

[![Python Version](https://img.shields.io/badge/Python-3.11%20%7C%203.12-blue?style=flat-square&logo=python)](https://www.python.org/)
[![Contributions](https://img.shields.io/badge/Contributions-Welcome-brightgreen?style=flat-square)](#)

</div>

This repository contains implementations of ML Operations required for deployment of data science and AI concepts, following courses by [Krish Naik](https://www.krishnaik.in/) on Udemy. It serves as a personal learning ledger and reference guide, and it will be updated continuously as new tools and frameworks emerge. I have added some of my own comments and code, so the files may vary. **Feel free to star it if you find it useful!** ⭐ 

---

## ⚙️ Requirements & Setup

To explore these projects, you need a solid understanding of Python and an enthusiasm for deploying data science and AI models. 

**Environment Setup:**
It is highly recommended to use an isolated virtual environment. You can use conda through installation of [Anaconda Navigator](https://www.anaconda.com/download) but recently `uv` has been in great demand as well. You can install uv package on your local desktop using the command `pip install uv` and you are all set!

**Using Conda:**
```bash
## Clone the repository
git clone "https://github.com/your-username/ML-Deployment-Bootcamp.git"
cd ML-Deployment-Bootcamp

## Create and activate a virtual environment (Python 3.11.x or 3.12.x)
conda create -n venv python=3.11.x
conda activate venv

## Install the dependencies
pip install -r requirements.txt
```

**Using uv:**
```bash
## Clone the repository
git clone "https://github.com/your-username/ML-Deployment-Bootcamp.git"
cd ML-Deployment-Bootcamp

## Create and activate a virtual environment (Python 3.11.x or 3.12.x)
uv venv
.venv\Scripts\activate

## Install the dependencies
uv add -r requirements.txt
```

## 📂 Repository Structure

### 🤖 1) MLOPs for automation and deployment

This part consists of different MLOPs related terminologies and how data science and ML models can be deployed, monitored, and scaled using the latest tools and frameworks. These resources are from Udemy's [Complete MLOps Bootcamp With 10+ End To End ML Projects](https://www.udemy.com/course/complete-mlops-bootcamp-with-10-end-to-end-ml-projects/) course by Krish Naik.

| <div align="center">⚡Project / 📂 Concept<img width="175" height="1"/></div> | <div align="center">💡 Description<img width="600" height="1"/></div> |
| :--- | :--- |
| **🔦 Flask Tutorial** | Gives an idea for using python to run web applications easily. <br><sub>*Tech:* <kbd>request</kbd> <kbd>Flask</kbd> <kbd>GET, POST, PUT, DELETE</kbd> <kbd>Jinja2 Template</kbd> <kbd>jsonify</kbd> <kbd>Postman</kbd> </sub>|
| **⏳ MLFLow** | Helps in tracking, visualizing, and comparing models in an efficient way. <br><sub>*Tech:* <kbd>mlflow</kbd> <kbd>log_metric</kbd> <kbd>log_param</kbd> <kbd>set_experiment</kbd> <kbd>register_model</kbd> </sub>|
| **📈 DVC and DAGsHub** | Helps in tracking different versions of data remotely with GitHub. <br><sub>*Tech:* <kbd>dvc init</kbd> <kbd>dvc add</kbd> <kbd>dvc checkout</kbd> <kbd>dvc pull</kbd> <kbd>dvc remote</kbd> </sub>|
| **🐋 Dockers** | A basic idea of deploying web applications with Dockers. <br><sub>*Tech:* <kbd>dockerhub</kbd> <kbd>docker image</kbd> <kbd>docker push</kbd> <kbd>docker pull</kbd> <kbd>docker compose</kbd> </sub>|
| **🛬 AirFlow** | Tells about automating ETL pipeline through orchestrating tasks. <br><sub>*Tech:* <kbd>apache-airflow</kbd> <kbd>Astro CLI</kbd> <kbd>PythonOperator</kbd> <kbd>DAG</kbd> <kbd>@task</kbd> </sub>|
| **🐱 GitHub Actions** | Helps in automating deployments through GitHub itself. <br><sub>*Tech:* <kbd>workflows</kbd> <kbd>github</kbd> <kbd>git</kbd> <kbd>events</kbd> <kbd>jobs</kbd> </sub>|
| **🙇🏾 Grafana Cloud** | Create dashboards with data source connections. <br><sub>*Tech:* <kbd>postgres</kbd> <kbd>AWS RDS</kbd> <kbd>grafana</kbd> <kbd>Faker</kbd> </sub>|
---

### 📽️ 2) MLOPs End-to-End Projects

This part is an extension of the MLOPs related terminologies, where end-to-end projects are implemented from scratch using various MLOPs tools and frameworks. These projects are from the same course; [Complete MLOps Bootcamp With 10+ End To End ML Projects](https://www.udemy.com/course/complete-mlops-bootcamp-with-10-end-to-end-ml-projects/) course by Krish Naik.

| <div align="center">⚡Project / 📂 Concept<img width="175" height="1"/></div> | <div align="center">💡 Description<img width="600" height="1"/></div> |
| :--- | :--- |
| **🫙 Machine Learning Pipeline** | An end-to-end ML project using MLFLow, DVC and DAGsHub. <br><sub>*Tech:* <kbd>RandomForestClassifier</kbd> <kbd>mlflow</kbd> <kbd>dvc push</kbd> <kbd>DAGsHub</kbd> <kbd>DVC stages</kbd> <kbd>yaml files</kbd> </sub>|
| **☁️ MLFLow with AWS Project** | Gives a foundation of how to integrate MLFLow with AWS Cloud. <br><sub>*Tech:* <kbd>AWS S3</kbd> <kbd>AWS EC2</kbd> <kbd>MLFlow</kbd> <kbd>ElasticNet</kbd> <kbd>IAM User</kbd> </sub>|
| **🍃 ETL Pipeline with Airflow** | Makes an end-to-end pipeline using Astro and AWS Cloud with Airflow. <br><sub>*Tech:* <kbd>AWS EC2</kbd> <kbd>airflow</kbd> <kbd>AWS RDS</kbd> <kbd>Astro Cloud</kbd> <kbd>HttpOperator</kbd> <kbd>Postgres</kbd> <kbd>connections</kbd> </sub>|
| **🐈‍⬛ GitHub Actions with DockerHub** | An automated workflow using a simple flask application. <br><sub>*Tech:* <kbd>.github/workflows</kbd> <kbd>CI-CD pipeline</kbd> <kbd>dockerhub</kbd> <kbd>yml configuration</kbd> </sub>|
| **⭐ End-to-End DS Project** | A DS project end-to-end with flask application. <br><sub>*Tech:* <kbd>DAGsHub</kbd> <kbd>mlflow</kbd> <kbd>pipelines</kbd> <kbd>yaml configuration</kbd> <kbd>flask</kbd> </sub>|
| **🛜 Network Security System** | An end-to-end DS project with deployment through FastAPI. <br><sub>*Tech:* <kbd>DAGsHub</kbd> <kbd>mlflow</kbd> <kbd>github</kbd> <kbd>AWS ECR</kbd> <kbd>AWS EC2</kbd> <kbd>FastAPI</kbd> </sub>|
| **☁️ AWS-Azure DS Project** | An DS project with multiple deployments through Flask. <br><sub>*Tech:* <kbd>AWS Beanstalk</kbd> <kbd>AWS ECR</kbd> <kbd>AWS EC2</kbd> <kbd>github-actions</kbd> <kbd>Azure Registry</kbd> <kbd>docker</kbd> </sub>|
| **💬 Text Summarization** | A project using NLP and Huggingface models. <br><sub>*Tech:* <kbd>huggingface</kbd> <kbd>data science</kbd> <kbd>tokenizer</kbd> <kbd>FastAPI</kbd></sub>|
| **🏹 AWS Sagemaker** | Deploying and train a model in AWS Sagemaker. <br><sub>*Tech:* <kbd>sagemaker</kbd> <kbd>boto3</kbd> <kbd>IAM User</kbd> <kbd>S3 bucket</kbd> <kbd>Entrypoint / Endpoint</kbd></sub>|
---
### 😶‍🌫️ 3) LLMOPs for GenAI deployment
---
### 🐎 4) LLMOPs End-to-End Projects

This part is also an extension of the MLOPs related terminologies, but with respect to Generative AI applications and their deployments in cloud. These projects are from courses [Complete MLOps Bootcamp With 10+ End To End ML Projects](https://www.udemy.com/course/complete-mlops-bootcamp-with-10-end-to-end-ml-projects/) and [LLMOps And AIOps Bootcamp With 8 End To End Projects
](https://www.udemy.com/course/llmops-and-aiops-bootcamp-with-9-end-to-end-projects/) course as well by Krish Naik.

| <div align="center">⚡Project / 📂 Concept<img width="175" height="1"/></div> | <div align="center">💡 Description<img width="600" height="1"/></div> |
| :--- | :--- |
| **😙 Generative AI with Cloud** | Some basic projects to begin with GenAI and NVIDIA and AWS Cloud. <br><sub>*Tech:* <kbd>sagemaker</kbd> <kbd>AWS Bedrock</kbd> <kbd>AWS Lambda</kbd> <kbd>API Gateway</kbd> <kbd>Postman</kbd> <kbd>NVIDIA Build</kbd> </sub>|


