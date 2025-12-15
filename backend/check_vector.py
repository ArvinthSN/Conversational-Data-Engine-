from app.core.config import settings
import psycopg2

try:
    print("Connecting...")
    conn = psycopg2.connect(settings.DATABASE_URL)
    cur = conn.cursor()
    print("Attempting to create vector extension...")
    cur.execute("CREATE EXTENSION IF NOT EXISTS vector")
    conn.commit()
    print("SUCCESS: Vector extension created/exists.")
except Exception as e:
    print(f"FAILURE: {e}")
