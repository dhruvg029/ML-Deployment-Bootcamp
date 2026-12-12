FROM python:3.8-alpine

## Creates an app folder in the image and copies everything to it
COPY . /app

## ENV: for any environment files

## Working directory
WORKDIR /app

## Installation of the libraries
RUN pip install -r requirements.txt

## EXPOSE: to expose the port

## command prompt command
CMD ["python","app.py"]