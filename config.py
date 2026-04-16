 
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = "mess-secret-key"

    DATABASE = os.path.join(BASE_DIR, "database", "mess.db")