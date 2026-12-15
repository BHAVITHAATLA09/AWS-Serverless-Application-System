
import json
import boto3
import uuid

s3 = boto3.client('s3')

BUCKET_NAME = 'application-files-2026-bhavi'

def lambda_handler(event, context):
    try:
        body = json.loads(event.get('body') or '{}')

        file_name = body.get('fileName', 'file.txt')
        file_content = body.get('fileContent', '')

        unique_name = str(uuid.uuid4()) + '-' + file_name

        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=unique_name,
            Body=file_content.encode('utf-8')
        )

        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'message': 'File uploaded successfully',
                'fileName': unique_name,
                'bucket': BUCKET_NAME
            })
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
