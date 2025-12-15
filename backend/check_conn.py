from app.core.config import settings
import psycopg2
import sys

print(f"DEBUG: Loaded Password: '{settings.DB_PASSWORD}'")
print(f"DEBUG: Target Database: '{settings.DB_NAME}'")

try:
    conn = psycopg2.connect(
        host=settings.DB_HOST,
        port=settings.DB_PORT,
        user=settings.DB_USER,
        password=settings.DB_PASSWORD,
        database=settings.DB_NAME
    )
    print("SUCCESS: Connection established.")
    conn.close()
except Exception as e:
    print(f"FAILURE: {e}")
