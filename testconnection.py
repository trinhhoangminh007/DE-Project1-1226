import os
from dotenv import load_dotenv
from minio import Minio
import psycopg2

load_dotenv()

# 1. Kết nối Python <-> MinIO
minio_client = Minio(
    os.getenv("MINIO_ENDPOINT"),
    access_key=os.getenv("MINIO_ACCESS_KEY"),
    secret_key=os.getenv("MINIO_SECRET_KEY"),
    secure=False
)
print("✅ MinIO OK! Buckets:", [b.name for b in minio_client.list_buckets()])

# 2. Kết nối Python <-> PostgreSQL
conn = psycopg2.connect(
    host=os.getenv("POSTGRES_HOST"),
    port=os.getenv("POSTGRES_PORT"),
    dbname=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD")
)
print("✅ Postgres OK! Database:", conn.info.dbname)
conn.close()
