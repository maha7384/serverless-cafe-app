# Serverless Cafe Application

## Project Overview
This project converts a traditional cafe application into an AWS serverless application.

## AWS Architecture
Customer → Amazon API Gateway → AWS Lambda → Amazon DynamoDB

## AWS Services Used
- Amazon API Gateway (HTTP API)
- AWS Lambda (Python 3.12)
- Amazon DynamoDB
- AWS CloudShell
- Amazon CloudWatch

## DynamoDB Table
Table name: CafeMenu

Sample menu items:
- Coffee – $3.50
- Tea – $2.50
- Sandwich – $6.50

## Lambda Function
Function name: CafeMenuFunction

The Lambda function scans the CafeMenu DynamoDB table and returns menu items as JSON.

## API Gateway
API name: CafeMenuAPI

Route: GET /menu

API endpoint:
https://7fosi07eu4.execute-api.us-west-2.amazonaws.com/menu

## Verification
The application was tested successfully using:
- AWS Lambda test event
- Web browser
- AWS CloudShell using curl

All three menu items were returned successfully.

## AWS Region
US West (Oregon) – us-west-2
