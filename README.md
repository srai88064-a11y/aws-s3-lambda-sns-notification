# Automated S3 File Upload Notification with Lambda and SNS

## Project overview
This project sends an email notification whenever a new object is uploaded to an Amazon S3 bucket.

**Flow:** Amazon S3 → AWS Lambda (Python) → Amazon SNS → Email

S3 emits an object-created event. Lambda receives the event, extracts the bucket and object key, and publishes a readable message to an SNS topic. SNS delivers the message to a confirmed email subscription.

## AWS services
- Amazon S3 — stores uploaded files and emits object-created events
- AWS Lambda — runs Python code in response to the S3 event
- Amazon SNS — delivers email notifications
- AWS IAM — grants Lambda permission to publish to SNS
- Amazon CloudWatch Logs — stores Lambda execution logs

## Architecture
```text
Upload file
    |
    v
Amazon S3 bucket
    | ObjectCreated event
    v
AWS Lambda (Python)
    | sns:Publish
    v
Amazon SNS topic
    |
    v
Confirmed email subscription
```

## Setup (AWS Console)

### 1. Create an SNS topic
1. Open Amazon SNS and create a **Standard** topic.
2. Use a name such as `s3-upload-notifications`.
3. Copy the topic ARN for the Lambda environment variable.

### 2. Subscribe your email
1. Open the topic and create a subscription.
2. Protocol: `Email`; endpoint: your email address.
3. Confirm the subscription from the email you receive.

### 3. Create an S3 bucket
1. Create a bucket in your chosen AWS Region.
2. Keep Block Public Access enabled.
3. The S3 bucket and SNS topic must be in the same Region for this configuration.

### 4. Create the Lambda function
1. Create a Lambda function using Python 3.x.
2. Choose or create an execution role with basic Lambda logging permissions.
3. Add the policy in `policies/lambda-sns-publish-policy.json` to the role, replacing the placeholder topic ARN with your actual SNS topic ARN.
4. In **Configuration → Environment variables**, add:
   - Key: `SNS_TOPIC_ARN`
   - Value: your SNS topic ARN
5. Paste the code from `lambda_function.py` into the Lambda code editor and deploy.

### 5. Configure the S3 trigger
1. Open the S3 bucket → **Properties** → **Event notifications** → **Create event notification**.
2. Event name: `new-object-trigger`.
3. Select **All object create events**.
4. Destination: **Lambda function**; select your function and save.
5. If prompted, allow S3 to invoke the Lambda function.

### 6. Test
Upload a small test file such as `hello.txt` to the bucket.
Check your email for the alert. Check Lambda **Monitor → View CloudWatch logs** if troubleshooting.

## Example notification
Subject: S3 Upload Notification

A new object was uploaded.
Bucket: `your-bucket-name`
Object: `hello.txt`

## Repository contents
- `lambda_function.py` — Lambda handler
- `policies/lambda-sns-publish-policy.json` — least-privilege SNS publish policy template
- `README.md` — setup, architecture, and testing instructions
- `screenshots/` — optional screenshots of your own completed deployment

## Security and cleanup
- Do not make the bucket public for this project.
- Do not commit AWS access keys, passwords, or private keys.
- Replace every placeholder in the IAM policy before using it.
- Delete the test resources when finished if you do not want ongoing charges. S3 storage, SNS usage, and other resources may incur costs depending on usage and account eligibility.

## What I learned
This project demonstrates event-driven serverless automation by connecting S3 events, Lambda Python processing, IAM permissions, SNS messaging, and CloudWatch logging.
