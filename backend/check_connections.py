
import sys
import os
import psycopg2
from dotenv import load_dotenv

# Add app to path to import config
sys.path.append(os.path.join(os.getcwd(), 'app'))

try:
    from app.core.config import settings
except ImportError:
    # If app import fails, just use default attempts or local parsing
    print("Could not import app settings, using defaults/env")
    settings = None

def check_db_connection():
    print("Checking Database Connection...")
    
    # Try getting values from settings or env or defaults
    host = getattr(settings, 'DB_HOST', 'localhost') if settings else os.getenv('DB_HOST', 'localhost')
    port = getattr(settings, 'DB_PORT', 5432) if settings else os.getenv('DB_PORT', 5432)
    user = getattr(settings, 'DB_USER', 'postgres') if settings else os.getenv('DB_USER', 'postgres')
    password = getattr(settings, 'DB_PASSWORD', '2626') if settings else os.getenv('DB_PASSWORD', '2626')
    dbname = getattr(settings, 'DB_NAME', 'talk_to_db_engine') if settings else os.getenv('DB_NAME', 'talk_to_db_engine')

    print(f"Attempting to connect to: {host}:{port} as {user} (db: {dbname})")
    
    try:
        conn = psycopg2.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=dbname,
            connect_timeout=5
        )
        conn.close()
        print("SUCCESS: Database connection established!")
        return True
    except psycopg2.OperationalError as e:
        print(f"FAILURE: Could not connect to database. Error: {e}")
        # Try connecting to default 'postgres' db to check if server is up at least
        try:
            print("Attempting to connect to default 'postgres' database...")
            conn = psycopg2.connect(
                host=host,
                port=port,
                user=user,
                password=password,
                database='postgres',
                connect_timeout=5
            )
            conn.close()
            print("SUCCESS: Connected to 'postgres' database. The target database '{dbname}' might not exist.")
            return "DB_MISSING"
        except Exception as e2:
             print(f"FAILURE: Could not connect to 'postgres' database either. Error: {e2}")
             return False
    except Exception as e:
        print(f"FAILURE: Unexpected error: {e}")
        return False

def check_env_vars():
    print("\nChecking Environment Variables...")
    load_dotenv()
    
    keys = ["GEMINI_API_KEY", "OPENAI_API_KEY", "DATABASE_URL"]
    for key in keys:
        if os.getenv(key):
            print(f"FOUND: {key}")
        else:
            print(f"MISSING: {key}")

if __name__ == "__main__":
    check_env_vars()
    check_db_connection()
