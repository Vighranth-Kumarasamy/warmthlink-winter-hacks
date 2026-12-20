import json
import uuid
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("WarmthLinkEntries")

def lambda_handler(event, context):
    method = event.get("httpMethod", "GET")

    if method == "GET":
        response = table.scan()
        return {
            "statusCode": 200,
            "headers": {"Access-Control-Allow-Origin": "*"},
            "body": json.dumps(response.get("Items", []))
        }

    if method == "POST":
        body = json.loads(event.get("body", "{}"))
        item = {
            "id": str(uuid.uuid4()),
            "title": body.get("title"),
            "category": body.get("category"),
            "location": body.get("location"),
            "contact": body.get("contact")
        }
        table.put_item(Item=item)
        return {
            "statusCode": 201,
            "headers": {"Access-Control-Allow-Origin": "*"},
            "body": json.dumps({"message": "Entry added", "item": item})
        }

    return {"statusCode": 400, "body": json.dumps({"error": "Unsupported method"})}
