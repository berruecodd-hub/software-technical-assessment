import base64
import os
import pandas as pd
from processing import dataProcessing
from analytics import analysis
from result import generateReport
import io
import boto3
import pandas as pd

s3 = boto3.client("s3")


def read_csv_from_s3(bucket: str, key: str) -> pd.DataFrame:
    obj = s3.get_object(Bucket=bucket, Key=key)
    return pd.read_csv(io.BytesIO(obj["Body"].read()))

def lambda_handler(event, context):
    df = read_csv_from_s3(
        bucket=os.environ["DATA_BUCKET"],
        key=os.environ["DATA_KEY"],
    )
    processed, deleted = dataProcessing(df)
    metrics = analysis(processed, deleted)

    pdf_path = generateReport(metrics, processed, df)  # must write to /tmp/...
    with open(pdf_path, "rb") as f:
        pdf_bytes = f.read()

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/pdf",
            "Content-Disposition": 'inline; filename="Final Report.pdf"',
            "Access-Control-Allow-Origin": "*",  # lock down to your frontend URL later
        },
        "body": base64.b64encode(pdf_bytes).decode("utf-8"),
        "isBase64Encoded": True,
    }