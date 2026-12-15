
import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ApplicationRecords')

def lambda_handler(event, context):
    try:
        body = json.loads(event.get('body') or '{}')

        record_id = body.get('recordId')

        if not record_id:
            return {
                'statusCode': 400,
                'body': json.dumps({'error': 'recordId is required'})
            }

        response = table.update_item(
            Key={'recordId': record_id},
            UpdateExpression='SET #n = :name, email = :email, message = :message',
            ExpressionAttributeNames={'#n': 'name'},
            ExpressionAttributeValues={
                ':name': body.get('name', ''),
                ':email': body.get('email', ''),
                ':message': body.get('message', '')
            },
            ReturnValues='ALL_NEW'
        )

        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'message': 'Updated successfully',
                **response['Attributes']
            })
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
