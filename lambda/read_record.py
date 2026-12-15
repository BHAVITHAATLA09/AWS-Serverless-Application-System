
import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ApplicationRecords')

def lambda_handler(event, context):
    try:
        response = table.scan()

        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'message': 'Records retrieved successfully',
                'records': response.get('Items', [])
            })
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
