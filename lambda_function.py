import json

def lambda_handler(event, context):
    print("Lambda triggered 🚀")

    # Events that triggered the Lambda
    print("Event:", json.dumps(event))

    return {
        'statusCode': 200,
        'body': json.dumps('Data processed successfully')
    }