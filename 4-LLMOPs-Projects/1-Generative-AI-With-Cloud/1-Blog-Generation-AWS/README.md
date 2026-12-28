# Blog Generation using Amazon Bedrock and AWS Lambda

A simple blog generation Generative AI application with AWS Lambda and Bedrock.

## Workflow

1) Create Lambda event, S3 Bucket, and use models from bedrock.
2) Write lambda function python script and deploy it on AWS Lambda.
3) Create an HTTP API Gateway (`/blog-generation` in this case and integrate with Lambda script.
4) Create a dev stage and deploy it manually to get a URL.
5) Send a POST request with Postman and get the results!

## Results:

<img width="1895" height="552" alt="image" src="https://github.com/user-attachments/assets/5c962dd2-2c4e-46d1-a0a5-85d28193f422" />
<img width="1907" height="427" alt="image" src="https://github.com/user-attachments/assets/8892927d-b907-478c-aa75-12cbcd37fc4a" />
<img width="1917" height="725" alt="image" src="https://github.com/user-attachments/assets/4ec0787f-f6e6-4c9c-a959-e25f94e7deb5" />

