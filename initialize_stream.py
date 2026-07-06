import boto3
from botocore.exceptions import ClientError

def check_streaming_vault(bucket_name):
    # Forcing standard regional configuration to wipe out the rogue .json cache
    s3 = boto3.client('s3', region_name='us-east-2')
    try:
        print(f"Connecting to media vault: {bucket_name}...")
        s3.head_bucket(Bucket=bucket_name)
        print("? Connection secure. Media vault is online and ready for streaming assets.")
    except ClientError as e:
        print(f"? Connection failed: {e.response['Error']['Message']}")

if __name__ == "__main__":
    BUCKET_NAME = "ashley-media-stream-bucket-2026"
    check_streaming_vault(BUCKET_NAME)
