import os

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'supersecretkey123')
    JWT_SECRET = os.getenv('JWT_SECRET', 'jwtsecret123')
    
    MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/retaildb')
    
    # For demo SQLite fallback:
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DATABASE_URL', 'sqlite:///./retail_orders.db'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False