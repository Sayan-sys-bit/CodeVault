
import os
import boto3
from botocore.config import Config

# Connect to Tigris
s3 = boto3.client(
    "s3",
    endpoint_url="https://t3.storage.dev",
    aws_access_key_id=os.environ["TIGRIS_ACCESS_KEY_ID"],
    aws_secret_access_key=os.environ["TIGRIS_SECRET_ACCESS_KEY"],
    region_name="auto",
    config=Config(
        signature_version="s3v4",
        s3={"addressing_style": "virtual"},
    ),
)

bucket = os.environ["TIGRIS_BUCKET_NAME"]

# List all uploaded files
try:
    paginator = s3.get_paginator("list_objects_v2")

    total_files = 0
    total_size = 0

    print("\n--- CodeVault Tigris Storage ---\n")

    for page in paginator.paginate(Bucket=bucket):
        for item in page.get("Contents", []):
            total_files += 1
            total_size += item["Size"]

            print(
                f"{item['Key']} - "
                f"{item['Size'] / (1024 * 1024):.2f} MB"
            )

    print("\n-------------------------------")
    print("Total files:", total_files)
    print(f"Total size: {total_size / (1024 * 1024):.2f} MB")
    print("TIGRIS CONNECTION SUCCESSFUL")

except Exception as error:
    print("ERROR:", error)
