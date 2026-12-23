
import os

from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")

if not MONGODB_URI:
    raise ValueError(
        "MONGODB_URI environment variable is missing. "
        "Check your local .env file or Render environment settings."
    )

client = MongoClient(MONGODB_URI)

# Verify MongoDB connection
try:
    client.admin.command("ping")
    print("MongoDB Atlas connected successfully!")

except Exception as error:
    print("MongoDB connection failed:", error)
    raise

# Select database
database = client["business_automation"]

# Select collections
business_collection = database["business_data"]
customer_collection = database["customers"]
research_collection = database["research_reports"]
