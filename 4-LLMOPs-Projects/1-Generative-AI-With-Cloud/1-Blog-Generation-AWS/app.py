'''
Script to get access to Bedrock API and Lambda.
This is updated based on the latest developments and varies from the code by Krish.
'''
import json
import os
from datetime import datetime, timezone
from botocore.exceptions import ClientError
import botocore.config
import boto3

## Fetch the region, model_id and default bucket name
REGION = os.getenv("AWS_REGION", "us-east-1")
MODEL_ID = os.getenv("BEDROCK_MODEL_ID", "us.meta.llama3-3-70b-instruct-v1:0")
DEFAULT_BUCKET = os.getenv("S3_BUCKET", "blog-user-dhruv")

## Get the bedrock configuration
bedrock_config = botocore.config.Config(
    read_timeout=300,
    retries={"max_attempts": 3, "mode": "standard"},
)

## Create a client for bedrock and S3 buckets
bedrock = boto3.client("bedrock-runtime", region_name = REGION, config = bedrock_config)
s3 = boto3.client("s3", region_name = REGION)

def blog_generate_using_bedrock(blogtopic: str, model_id: str = MODEL_ID) -> str:
    '''
    Function to generate blogs using bedrock
    '''
    try:
        response = bedrock.converse(
            modelId = model_id,
            system = [
                {
                    "text": "You are a concise technical writer. Write clear, well-structured blog posts."
                }
            ],
            messages = [
                {
                    "role": "user",
                    "content": [
                        {"text": f"Write a 200-word blog on the topic: {blogtopic}"}
                    ],
                }
            ],
            inferenceConfig = {
                "maxTokens": 512,
                "temperature": 0.5,
                "topP": 0.9,
            },
        )

        content_blocks = response["output"]["message"]["content"]
        return "".join(
            block["text"] for block in content_blocks if "text" in block
        ).strip()
    
    except ClientError as e:
        print(f"Bedrock ClientError generating blog: {e}")
        return ""
    
    except Exception as e:
        print(f"Error generating blog: {e}")
        return ""

def save_blog_details_s3(s3_key: str, s3_bucket: str, generate_blog: str) -> None:
    '''
    Function to save blog details to the S3 bucket
    '''
    s3.put_object(
        Bucket = s3_bucket,
        Key = s3_key,
        Body = generate_blog.encode("utf-8"),
        ContentType = "text/plain; charset=utf-8",
    )

    print(f"Blog saved to s3://{s3_bucket}/{s3_key}")

def lambda_handler(event, context):
    '''
    Function to handle AWS Lambda
    '''
    raw_body = event.get("body", event) if isinstance(event, dict) else {}
    payload = json.loads(raw_body) if isinstance(raw_body, str) else raw_body
    blogtopic = payload.get("blog_topic")

    if not blogtopic:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": "Missing 'blog_topic' in request body"}),
        }

    generated_blog = blog_generate_using_bedrock(blogtopic=blogtopic)
    if not generated_blog:
        return {
            "statusCode": 502,
            "body": json.dumps({"error": "No blog was generated"}),
        }

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    s3_key = f"blog-output/{timestamp}.txt"
    
    ## Save the blog details
    save_blog_details_s3(s3_key, DEFAULT_BUCKET, generated_blog)

    return {
        "statusCode": 200,
        "body": json.dumps(
            {
                "message": "Blog generation completed",
                "bucket": DEFAULT_BUCKET,
                "key": s3_key,
            }
        ),
    }

