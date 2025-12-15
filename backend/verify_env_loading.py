
import os
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GEMINI_API_KEY")
if key:
    print(f"GEMINI_API_KEY found: {key[:5]}...{key[-5:]}")
else:
    print("GEMINI_API_KEY NOT found in environment")

# Check file content directly
print("\nFile content check:")
if os.path.exists('.env'):
    with open('.env', 'r') as f:
        content = f.read()
        if "GEMINI_API_KEY" in content:
            print("GEMINI_API_KEY is present in .env file text")
            # Find the line
            for line in content.splitlines():
                if "GEMINI_API_KEY" in line:
                    print(f"Line in file: {line[:20]}...")
        else:
            print("GEMINI_API_KEY not found in .env text")
else:
    print(".env file does not exist")
