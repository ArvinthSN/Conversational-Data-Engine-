
import os

env_content = """# Application
APP_NAME="Talk To Database Engine"
APP_VERSION="1.0.0"
DEBUG_MODE=True

# Database
DATABASE_URL="postgresql://postgres:2626@localhost:5432/talk_to_db_engine"
DB_HOST="localhost"
DB_PORT=5432
DB_NAME="talk_to_db_engine"
DB_USER="postgres"
DB_PASSWORD="2626"

# API Keys (REQUIRED for Voice/NLP features)
# Get a free key from: https://aistudio.google.com/app/apikey
GEMINI_API_KEY=""
OPENAI_API_KEY=""

# Server
BACKEND_HOST="0.0.0.0"
BACKEND_PORT=8000
ALLOWED_ORIGINS=["http://localhost:5173", "http://localhost:3000"]

# Embedding
EMBEDDING_MODEL="all-MiniLM-L6-v2"
"""

with open('.env', 'w') as f:
    f.write(env_content)

print("Created .env file successfully.")
