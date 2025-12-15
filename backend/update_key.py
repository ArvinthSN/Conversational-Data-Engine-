
import os

key = "AIzaSyDwsVb5saEtKsh6a_s_PavQGlLUJ1YtS9A"

# Read existing content
with open('.env', 'r') as f:
    lines = f.readlines()

# Update key
new_lines = []
for line in lines:
    if line.startswith("GEMINI_API_KEY="):
        new_lines.append(f'GEMINI_API_KEY="{key}"\n')
    else:
        new_lines.append(line)

# Write back
with open('.env', 'w') as f:
    f.writelines(new_lines)

print("Updated API key in .env")
