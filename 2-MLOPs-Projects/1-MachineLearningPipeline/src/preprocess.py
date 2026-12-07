import pandas as pd
import sys
import yaml
import os

## Load parameters from params.yaml
params = yaml.safe_load(open("params.yaml"))['preprocess']

## Create a function to preprocess data
def preprocess(input_path, output_path):
    data = pd.read_csv(input_path)
    
    os.makedirs(os.path.dirname(output_path), exist_ok = True)
    data.to_csv(output_path, header = None, index = False)
    
    print(f"Preprocesses data saved to {output_path}")

if __name__ == "__main__":
    preprocess(params["input"], params["output"])
