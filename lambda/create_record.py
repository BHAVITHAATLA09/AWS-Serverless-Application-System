
import json
import boto3
import uuid

dynamodb = boto3.resource('dynamodb')
sns = boto3.client('sns')

table = dynamodb.Table('ApplicationRecords')

TOPIC_ARN = 'arn:aws:sns:us-east-1:163742164203:ApplicationRecordsNotifications'

def lambda_handler(event, context):
    try:
        body = json.loads(event.get('body') or '{}')

        record_id = str(uuid.uuid4())

        item = {
            'recordId': record_id,
            'name': body.get('name', ''),
            'email': body.get('email', ''),
            'message': body.get('message', '')
        }

        table.put_item(Item=item)

        sns.publish(
            TopicArn=TOPIC_ARN,
            Subject='New Application Record Created',
            Message=json.dumps(item, indent=2)
        )

        return {
            'statusCode': 201,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'message': 'Record created successfully',
                'record': item
            })
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
