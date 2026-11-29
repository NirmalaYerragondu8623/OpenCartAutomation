import mysql.connector
from mysql.connector import Error
from utilities.config import DB_HOST,DB_NAME,DB_PASSWORD,DB_PORT,DB_USER

class Database:
    def __init__(self):
        self.connection=None

    def connect(self):
        try:
            self.connection=mysql.connector.connect(
                host=DB_HOST,
                user=DB_USER,
                password=DB_PASSWORD,
                database=DB_NAME,
                port=DB_PORT
            )

            if self.connection.is_connected():
                print("Database connection successful!")

            return self.connection
        
        except Error as e:
            print("Database connection failed:",e)
            raise

    def fetch_one(self,query,params=None):
        cursor=self.connection.cursor(dictionary=True)
        cursor.execute(query,params)
        result=cursor.fetchone()
        cursor.close()
        return result

    def fetch_all(self,query,params=None):
        cursor=self.connection.cursor(dictionary=True)
        cursor.execute(query,params)
        result=cursor.fetchall()
        cursor.close()
        return result

    def close(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("Database connection closed.")