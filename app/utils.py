# utils.py

from pymongo import MongoClient
from passlib.context import CryptContext

# MongoDB connection
mongo_client = MongoClient("mongodb://localhost:27017/")  # change if needed

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)
