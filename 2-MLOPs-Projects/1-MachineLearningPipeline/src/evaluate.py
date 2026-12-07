## Preprocessing --> Training --> Evaluate

## DVC Stage 1--> stage 2--> Stage 3: To add a stage use this command:
## dvc stage add -n preprocess \
    ## -p preprocess.input,preprocess.output \
    ## -d src/preprocess.py -d data/raw/data.csv \
    ## -o data/processed/data.csv \
    ## python src/preprocess.py
## Parameters:
## -n: name of the process
## -p: Tracking the parameters
## -d: the dependencies
## -o: output of the pipeline

## After running the command in Gitbash or CMD, a dvc.yaml file is created

## Inside the pipeline:
## 1. MLFlow Experiments
## 2. DVC Data Versioning

import pandas as pd
import pickle
from sklearn.metrics import accuracy_score
import yaml
import os
import mlflow
from urllib.parse import urlparse

## In DAGshub: REMOTE --> Experiments ; https://dagshub.com/krishnaik06/machinelearningpipeline.mlflow
os.environ['MLFLOW_TRACKING_URI'] = "<MLFLOW-TRACKING-URL>"

## Repository owner username
os.environ['MLFLOW_TRACKING_USERNAME'] = "dhruvg029"

## In DAGshub: Data --> DVC --> SETUP CREDENTIALS --> SECRET ACCESS KEY
os.environ["MLFLOW_TRACKING_PASSWORD"] = "<MLFLOW-TRACKING-PASSWORD>"

## Load parameters from params.yaml
params = yaml.safe_load(open("params.yaml"))["train"]

## Evaluate the model
def evaluate(data_path, model_path):
    
    data = pd.read_csv(data_path)
    X = data.drop(columns = ["Outcome"])
    y = data["Outcome"]

    mlflow.set_tracking_uri("<MLFLOW-TRACKING-URL>")

    ## Load the model from the disk
    model = pickle.load(open(model_path,'rb'))

    ## Get the predictions
    predictions = model.predict(X)
    accuracy = accuracy_score(y,predictions)
    
    ## Log metrics to MLFLOW
    mlflow.log_metric("accuracy", accuracy)
    
    print("Model accuracy:{accuracy}")

if __name__ == "__main__":
    evaluate(params["data"], params["model"])
