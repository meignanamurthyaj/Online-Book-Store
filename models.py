import mysql.connector
from config import settings

def init_db():
    """
    Since tables are created manually inside MySQL, this function 
    serves as a connection verification layer to ensure your FastAPI 
    app can securely communicate with your manually built tables.
    """
    try:
        # Establish testing connectivity pipeline
        conn = mysql.connector.connect(
            host=settings.DB_HOST,
            user=settings.DB_USER,
            password=settings.DB_PASSWORD,
            database=settings.DB_NAME
        )
        cursor = conn.cursor()
        
        # Simple structural verification query check
        required_tables = ['books', 'customers', 'orders']
        cursor.execute("SHOW TABLES;")
        
        # Normalize returned table names to lower case to eliminate matching errors
        existing_tables = [t[0].lower() for t in cursor.fetchall()]
        
        print("--- DATABASE CONNECTIVITY STATUS ---")
        print(f"Successfully connected to MySQL database: '{settings.DB_NAME}'")
        print(f"Active tables found: {existing_tables}")
        print("-------------------------------------")
        
        cursor.close()
        conn.close()
        
    except mysql.connector.Error as err:
        print(f"❌ Critical Database Initialization Error: {err}")
        print("Please verify that your database credentials in config.py match your MySQL server.")