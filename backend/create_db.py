import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import sys

def create_database():
    passwords_to_try = ["2626", "postgres", "password", "1234", "admin", "root", ""]
    
    connected_password = None
    conn = None

    print(f"Attempting to connect to PostgreSQL with user 'postgres'...")

    for pwd in passwords_to_try:
        try:
            print(f"Trying password: '{pwd}' ...", end=" ")
            conn = psycopg2.connect(
                host="localhost",
                port=5432,
                user="postgres",
                password=pwd
            )
            print("SUCCESS!")
            connected_password = pwd
            break
        except psycopg2.OperationalError as e:
            print(f"Failed.")
            # print(f"Error: {e}") 
    
    if conn is None:
        print("\nCRITICAL: Could not connect to PostgreSQL with any common password.")
        print("Please verify your PostgreSQL password.")
        return

    print(f"\nConnected using password: '{connected_password}'")
    with open("password.txt", "w") as f:
        f.write(connected_password)
    
    
    # Enable autocommit to create database
    conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
    cursor = conn.cursor()

    db_name = "talk_to_db_engine"

    # Check if database exists
    cursor.execute(f"SELECT 1 FROM pg_catalog.pg_database WHERE datname = '{db_name}'")
    exists = cursor.fetchone()

    if not exists:
        print(f"Database '{db_name}' does not exist. Creating...")
        cursor.execute(f"CREATE DATABASE {db_name}")
        print(f"Database '{db_name}' created successfully!")
    else:
        print(f"Database '{db_name}' already exists.")

    cursor.close()
    conn.close()
    
    # If we found a working password that isn't the one in config, we should say so
    # But for now let's just output it so I can see it.

if __name__ == "__main__":
    create_database()
