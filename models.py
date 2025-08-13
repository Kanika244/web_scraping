from database import db

def get_scraped_data_collection():
    return db["scraped_data"]