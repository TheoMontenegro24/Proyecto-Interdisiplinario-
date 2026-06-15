import os
import uuid
from datetime import datetime

import boto3

BUCKET_NAME = os.getenv("AWS_BUCKET")

REGION = os.getenv("AWS_REGION")

ACCESS_KEY = os.getenv("AWS_ACCESS_KEY")

SECRET_KEY = os.getenv("AWS_SECRET_KEY")

s3 = boto3.client(
    "s3",
    aws_access_key_id=ACCESS_KEY,
    aws_secret_access_key=SECRET_KEY,
    region_name=REGION
)


def subir_imagen(file):

    extension = file.filename.split(".")[-1].lower()

    nombre = f"{uuid.uuid4()}.{extension}"

    fecha = datetime.now()

    key = f"publicaciones/{fecha.year}/{fecha.month}/{nombre}"

    s3.upload_fileobj(
        file.file,
        BUCKET_NAME,
        key,
        ExtraArgs={
            "ContentType": file.content_type
        }
    )

    return key


def obtener_url(key):

    return f"https://{BUCKET_NAME}.s3.{REGION}.amazonaws.com/{key}"


def eliminar_imagen(key):

    s3.delete_object(
        Bucket=BUCKET_NAME,
        Key=key
    )