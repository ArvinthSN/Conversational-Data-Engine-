
import sys
import os
import psycopg2
from dotenv import load_dotenv

# Add app to path to import config
sys.path.append(os.path.join(os.getcwd(), 'app'))

try:
    from app.core.config import settings
except ImportError:
    load_dotenv()
    settings = None

def install_extension():
    print("Installing pgvector extension...")
    
    host = getattr(settings, 'DB_HOST', 'localhost') if settings else os.getenv('DB_HOST', 'localhost')
    port = getattr(settings, 'DB_PORT', 5432) if settings else os.getenv('DB_PORT', 5432)
    user = getattr(settings, 'DB_USER', 'postgres') if settings else os.getenv('DB_USER', 'postgres')
    password = getattr(settings, 'DB_PASSWORD', '2626') if settings else os.getenv('DB_PASSWORD', '2626')
    dbname = getattr(settings, 'DB_NAME', 'talk_to_db_engine') if settings else os.getenv('DB_NAME', 'talk_to_db_engine')

    try:
        conn = psycopg2.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=dbname
        )
        conn.autocommit = True
        cursor = conn.cursor()
        
        print(f"Connected to {dbname}. Executing CREATE EXTENSION...")
        cursor.execute("CREATE EXTENSION IF NOT EXISTS vector;")
        print("SUCCESS: 'vector' extension enabled.")
        
        cursor.close()
        conn.close()
        return True
    
    except Exception as e:
        print(f"FAILURE: Could not install extension. Error: {e}")
        return False

if __name__ == "__main__":
    install_extension()
