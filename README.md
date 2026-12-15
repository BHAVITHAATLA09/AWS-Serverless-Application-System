# AWS Serverless Application System

## Project Overview

The AWS Serverless Application System is a cloud-based application that allows users to create, read, update and delete application records, upload files, and receive email notifications.

The project uses AWS managed services to build a scalable serverless architecture without managing servers.

## AWS Services Used

| AWS Service | Purpose |
|---|---|
| Amazon API Gateway | Handles API requests |
| AWS Lambda | Executes backend functions |
| Amazon DynamoDB | Stores application records |
| Amazon S3 | Stores uploaded files |
| Amazon SNS | Sends email notifications |
| Amazon CloudWatch | Monitors Lambda execution logs |

## Architecture

flowchart TD
    A[User] --> B[Amazon API Gateway]

    B --> C[CreateRecord Lambda]
    B --> D[ReadRecord Lambda]
    B --> E[UpdateRecord Lambda]
    B --> F[DeleteRecord Lambda]
    B --> G[UploadFileToS3 Lambda]

    C --> H[(Amazon DynamoDB)]
    D --> H
    E --> H
    F --> H

    C --> I[Amazon SNS]
    I --> J[Email Notification]

    G --> K[Amazon S3]

    C --> L[Amazon CloudWatch]
    D --> L
    E --> L
    F --> L
    G --> L
## Lambda Functions

- CreateRecord – Creates new application records.
- ReadRecord – Retrieves application records.
- UpdateRecord – Updates existing records.
- DeleteRecord – Deletes records.
- UploadFileToS3 – Uploads files to Amazon S3.

## API Endpoints

Base URL:

`https://108dseku81.execute-api.us-east-1.amazonaws.com`

| Method | Endpoint | Function |
|---|---|---|
| POST | /records | Create record |
| GET | /records | Read records |
| PUT | /records | Update record |
| DELETE | /records | Delete record |
| POST | /upload | Upload file |

## Testing and Results

- Successfully tested record creation.
- Successfully retrieved records from DynamoDB.
- Successfully updated and deleted records.
- Verified SNS email notifications.
- Successfully uploaded files to S3 through Lambda and API Gateway.
- Verified Lambda execution logs in CloudWatch.

## S3 Bucket

`application-files-2026-bhavi`

## SNS Topic

`ApplicationRecordsNotifications`

## Technologies

- AWS Cloud
- Python 3
- Amazon API Gateway
- AWS Lambda
- Amazon DynamoDB
- Amazon S3
- Amazon SNS
- Amazon CloudWatch

## Project Outcome

Successfully implemented and tested a serverless application using multiple AWS services. The project demonstrates cloud-based backend development, database operations, file storage, email notifications and monitoring.

## Author

Bhavitha
