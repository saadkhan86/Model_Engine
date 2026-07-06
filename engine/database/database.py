from pymongo import MongoClient
from engine.config.environment_config import environment
from engine.utils.logger import logger

client = MongoClient(environment.MONGO_DB_URI)
database = client[environment.DATABASE_NAME]

def connect():
    try:
        client.admin.command("ping")
        logger.success("MongoDB Connected")
    except Exception as e:
        logger.error(e)
        raise