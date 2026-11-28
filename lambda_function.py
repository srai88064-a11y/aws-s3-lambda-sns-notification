import json
import os
import urllib.parse

import boto3

sns = boto3.client("sns")
TOPIC_ARN = os.environ["SNS_TOPIC_ARN"]


def lambda_handler(event, context):
    """Handle S3 ObjectCreated events and publish an email alert to SNS."""
    records = event.get("Records", [])
    published = 0

    for record in records:
        if record.get("eventSource") != "aws:s3":
            continue

        bucket_name = record["s3"]["bucket"]["name"]
        # S3 event object keys are URL-encoded; decode spaces and special characters.
        object_key = urllib.parse.unquote_plus(record["s3"]["object"]["key"])
        event_name = record.get("eventName", "ObjectCreated")

        message = (
            "A new file was uploaded to your S3 bucket.\n\n"
            f"Bucket: {bucket_name}\n"
            f"File: {object_key}\n"
            f"Event: {event_name}\n"
        )

        sns.publish(
            TopicArn=TOPIC_ARN,
            Subject="S3 Upload Notification",
            Message=message,
        )
        published += 1

    print(json.dumps({"records_received": len(records), "notifications_published": published}))
    return {"statusCode": 200, "body": f"Published {published} notification(s)."}
