import requests
import boto3
import json
from datetime import datetime

# API Endpoint
url = "https://6a508b2bc576c846dcb98729.mockapi.io/orders"

# Create S3 client
s3 = boto3.client("s3")

# Extract data from API
response = requests.get(url)
response.raise_for_status()
data = response.json()

# File name with timestamp
file_name = f"orders/orders_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

# Upload to S3
s3.put_object(
    Bucket="charan-retail-processed-data",
    Key=file_name,
    Body=json.dumps(data),
    ContentType="application/json"
)

print(f"Data uploaded successfully to s3://charan-retail-raw-data/{file_name}")
