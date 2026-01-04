import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG  # <--- Import the config we just made!

def get_db_connection():
    try:
        # Use the dictionary from config.py using **kwargs unpacking
        connection = mysql.connector.connect(**DB_CONFIG)
        
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Error while connecting to MySQL: {e}")
        return None

def execute_query(query, params=None):
    conn = get_db_connection()
    if conn is None:
        return None
    
    cursor = conn.cursor(dictionary=True)
    try:
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        
        if query.strip().upper().startswith("SELECT"):
            result = cursor.fetchall()
            return result
        else:
            conn.commit()
            return cursor.lastrowid
    except Error as e:
        print(f"Failed to execute query: {e}")
        return None
    finally:
        if conn and conn.is_connected():
            cursor.close()
            conn.close()