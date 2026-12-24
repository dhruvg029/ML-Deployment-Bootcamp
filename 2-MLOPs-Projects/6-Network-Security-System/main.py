from network_security.components.data_ingestion import DataIngestion
from network_security.components.data_validation import DataValidation
from network_security.components.data_transformation import DataTransformation
from network_security.exception.exception import NetworkSecurityException
from network_security.logging.logger import logging
from network_security.entity.config_entity import DataIngestionConfig, DataValidationConfig, DataTransformationConfig
from network_security.entity.config_entity import TrainingPipelineConfig
from network_security.components.model_trainer import ModelTrainer
from network_security.entity.config_entity import ModelTrainerConfig
import sys

if __name__ == '__main__':
    try:
        ## Get the training pipeline config
        training_pipeline_config = TrainingPipelineConfig()
        
        ## Get the data ingestion config
        data_ingestion_config = DataIngestionConfig(training_pipeline_config)
        
        ## Perform data ingestion
        data_ingestion = DataIngestion(data_ingestion_config)
        logging.info("Initiate the data ingestion")
        
        ## Create data ingestion artifact
        dataingestion_artifact = data_ingestion.initiate_data_ingestion()
        logging.info("Data Initiation Completed")
        print(dataingestion_artifact)
        
        ## Get the data validation config
        data_validation_config = DataValidationConfig(training_pipeline_config)
        
        ## Perform data validation
        data_validation = DataValidation(dataingestion_artifact, data_validation_config)
        logging.info("Initiate the data Validation")
        
        ## Create data validation artifact
        data_validation_artifact = data_validation.initiate_data_validation()
        logging.info("data Validation Completed")
        print(data_validation_artifact)
        
        ## Get the data transformation config
        data_transformation_config = DataTransformationConfig(training_pipeline_config)
        logging.info("data transformation started")
        
        ## Perform data transformation
        data_transformation = DataTransformation(data_validation_artifact,data_transformation_config)
        
        ## Create the data transformation artifact
        data_transformation_artifact = data_transformation.initiate_data_transformation()
        print(data_transformation_artifact)
        logging.info("Data transformation completed")

        logging.info("Model Training Started")
        model_trainer_config = ModelTrainerConfig(training_pipeline_config)
        model_trainer = ModelTrainer(model_trainer_config = model_trainer_config, data_transformation_artifact = data_transformation_artifact)
       
        ## Create model training artifact
        model_trainer_artifact = model_trainer.initiate_model_trainer()
        logging.info("Model Training artifact created")

    except Exception as e:
           raise NetworkSecurityException(e, sys)
