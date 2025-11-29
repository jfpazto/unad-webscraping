import boto3
import json
from datetime import datetime
from io import StringIO

class S3Utils:
    def __init__(self, bucket_name):
        self.s3_client = boto3.client('s3')
        self.bucket_name = bucket_name
    
    def upload_csv(self, dataframe, key):
        csv_buffer = StringIO()
        dataframe.to_csv(csv_buffer, index=False)
        self.s3_client.put_object(
            Bucket=self.bucket_name,
            Key=key,
            Body=csv_buffer.getvalue()
        )
        print(f"✅ Archivo guardado en S3: s3://{self.bucket_name}/{key}")
