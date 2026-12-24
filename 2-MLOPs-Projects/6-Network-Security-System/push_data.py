import os
import sys
import json

## Route certificates; for security connections
import certifi

from network_security.exception.exception import NetworkSecurityException
from network_security.logging.logger import logging

import pandas as pd
import numpy as np

## For MongoDB database
import pymongo

from dotenv import load_dotenv
load_dotenv()

MONGO_DB_URL = os.getenv("MONGO_DB_URL")
print(MONGO_DB_URL)

## Trusted certificate authorities
ca = certifi.where()

class NetworkDataExtract():
    def __init__(self):
        try:
            pass
        except Exception as e:
            raise NetworkSecurityException(e, sys)

    ## Function to convert CSV file to JSON
    def csv_to_json_convertor(self, file_path):
        try:
            ## Read the dataset
            data = pd.read_csv(file_path)
            
            ## To not add an index
            data.reset_index(drop = True, inplace = True)
            
            ## Convert to json, transpose the data
            records = list(json.loads(data.T.to_json()).values())
            
            return records
        
        except Exception as e:
            raise NetworkSecurityException(e, sys)

    ## Function to insert data to mongoDB
    def insert_data_mongodb(self, records, database, collection):
        try:
            self.database = database
            self.collection = collection
            self.records = records

            ## Connection with the Mongo Client in Atlas
            self.mongo_client = pymongo.MongoClient(MONGO_DB_URL)
            self.database = self.mongo_client[self.database]
            
            self.collection = self.database[self.collection]
            self.collection.insert_many(self.records)
            
            return(len(self.records))
        
        except Exception as e:
            raise NetworkSecurityException(e,sys)
        
if __name__ == '__main__':
    
    ## Get the file path
    FILE_PATH = "network_data\phisingData.csv"
    
    ## Form a database name and collection
    DATABASE = "Dhruvvii"
    Collection = "NetworkData"

    ## Convert csv to json data
    networkobj = NetworkDataExtract()
    records = networkobj.csv_to_json_convertor(file_path = FILE_PATH)
    print(records)
    
    ## Insert data to mongodb
    no_of_records = networkobj.insert_data_mongodb(records, DATABASE, Collection)
    print(no_of_records)
        


