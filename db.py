from pymongo import MongoClient
import os

MONGO_HOST = os.getenv('MONGO_HOST','mongo-0.mongo')
MONGO_PORT = os.getenv('MONGO_PORT', '27017')
MONGO_USERNAME = os.getenv('MONGO_USERNAME', 'admin')
MONGO_PASSWORD = os.getenv('MONGO_PASSWORD', 'secretpass')  
MONGO_DB = os.getenv('MONGO_DB', 'threat_db')
MONGO_AUTH_SOURCE = os.getenv('MONGO_AUTH_SOURCE', 'admin')

MONGO_URL = f"mongodb://{MONGO_USERNAME}:{MONGO_PASSWORD}@{MONGO_HOST}:{MONGO_PORT}/{MONGO_DB}?authSource={MONGO_AUTH_SOURCE}"
myclient = MongoClient(MONGO_URL)
my_col = myclient['threat_col']
