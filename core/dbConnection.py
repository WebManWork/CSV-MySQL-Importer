import mysql.connector
import os
from dotenv import load_dotenv

base = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(base,"..",".env")

# Load .env file
load_dotenv(env_path)

class DbConnection:
    def __init__(self):
        self.host = os.getenv("DB_HOST")
        self.port = os.getenv("DB_PORT")
        self.user = os.getenv("DB_USER")
        self.passwd = os.getenv("DB_PASSWORD")
        self.db = os.getenv("DB_NAME")

    # connect to DB
    def connect(self):
        conn = mysql.connector.connect(host=self.host,port=self.port,user=self.user,password=self.passwd,database=self.db)
        return conn
    