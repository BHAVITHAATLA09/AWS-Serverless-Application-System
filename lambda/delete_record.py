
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

        table.delete_item(
            Key={'recordId': record_id}
        )

        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'message': 'Deleted successfully',
                'recordId': record_id
            })
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
