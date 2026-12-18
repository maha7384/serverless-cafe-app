import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('CafeMenu')

def lambda_handler(event, context):
    try:
        response = table.scan()
        items = response['Items']

        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json'
            },
            'body': json.dumps(items, default=float)
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
