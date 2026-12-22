
import os
from pathlib import Path
import boto3

# Tigris credentials from environment variables
ACCESS_KEY = os.environ["TIGRIS_ACCESS_KEY_ID"]
SECRET_KEY = os.environ["TIGRIS_SECRET_ACCESS_KEY"]
BUCKET_NAME = os.environ["TIGRIS_BUCKET_NAME"]
ENDPOINT_URL = os.environ.get(
    "TIGRIS_ENDPOINT_URL",
    "https://t3.storage.dev"
)

# Connect to Tigris
s3 = boto3.client(
    "s3",
    endpoint_url=ENDPOINT_URL,
    aws_access_key_id=ACCESS_KEY,
    aws_secret_access_key=SECRET_KEY,
    region_name="auto",
)

# Local media folder
MEDIA_DIR = Path("media")

if not MEDIA_DIR.exists():
    raise FileNotFoundError("The media folder was not found.")

# Upload all PDF files, preserving their relative paths
pdf_files = list(MEDIA_DIR.rglob("*.pdf"))

if not pdf_files:
    print("No PDF files found.")
else:
    for file_path in pdf_files:
        object_key = file_path.relative_to(MEDIA_DIR).as_posix()

        try:
            s3.upload_file(
                str(file_path),
                BUCKET_NAME,
                object_key,
                ExtraArgs={"ContentType": "application/pdf"}
            )
            print(f"Uploaded: {object_key}")

        except Exception as error:
            print(f"FAILED: {object_key}")
            print(error)

    print("\nUpload process finished.")
    print(f"PDF files found: {len(pdf_files)}")
