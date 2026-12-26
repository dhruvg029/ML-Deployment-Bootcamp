from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
from src.textSummarizer.entity import ModelTrainerConfig
from transformers import TrainingArguments, Trainer
from transformers import DataCollatorForSeq2Seq
from datasets import load_from_disk
import torch
import os

class ModelTrainer:
    def __init__(self, config: ModelTrainerConfig):
        self.config = config

    def train(self):
        
        ## Check for device if cuda else cpu
        device = "cuda" if torch.cuda.is_available() else "cpu"
        
        ## Load the pretrained weights of the model
        tokenizer = AutoTokenizer.from_pretrained(self.config.model_ckpt)
        
        ## Get the model to cuda / cpu
        model_pegasus = AutoModelForSeq2SeqLM.from_pretrained(
            self.config.model_ckpt, use_safetensors=True
        ).to(device)
        seq2seq_data_collator = DataCollatorForSeq2Seq(tokenizer, model=model_pegasus)

        ## loading the data
        dataset_samsum_pt = load_from_disk(self.config.data_path)

        trainer_args = TrainingArguments(
            output_dir = 'pegasus-samsum', num_train_epochs = 1, warmup_steps = 500,
            per_device_train_batch_size = 1, per_device_eval_batch_size = 1,
            weight_decay = 0.01, logging_steps = 10, eval_strategy = 'steps', 
            eval_steps = 500, save_steps = 1e6, gradient_accumulation_steps = 16
        )

        trainer = Trainer(
            model = model_pegasus, args = trainer_args, processing_class = tokenizer, 
            data_collator = seq2seq_data_collator, train_dataset = dataset_samsum_pt["test"], 
            eval_dataset = dataset_samsum_pt["validation"]
        )
        
        trainer.train()

        ## Save model
        model_pegasus.save_pretrained(os.path.join(self.config.root_dir,"pegasus-samsum-model"))
        
        ## Save tokenizer
        tokenizer.save_pretrained(os.path.join(self.config.root_dir,"tokenizer"))


