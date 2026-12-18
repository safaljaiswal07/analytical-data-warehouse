
import os
import psycopg2
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Read database configuration
DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD")
}

# Connect to PostgreSQL
try:
    connection = psycopg2.connect(**DB_CONFIG)

    print("Successfully connected to PostgreSQL!")

    connection.close()
    print("Database connection closed.")

except Exception as error:
    print("Database connection failed:", error)
