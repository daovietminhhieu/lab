import pyodbc
import mysql.connector

def get_sqlserver_connection():
    try:
        conn = pyodbc.connect(
            "DRIVER={ODBC Driver 17 for SQL Server};"
            "SERVER=localhost;"
            "DATABASE=HUMAN_BAITAP;"
            "UID=sa;"
            "PWD=123456",
            timeout=5
        )
        print("Kết nối SQL Server thành công")
        return conn
    except pyodbc.Error as e:
        print(f"Lỗi kết nối SQL Server: {e}")
        raise

def get_mysql_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="123456",
            database="payroll_baitap",
            autocommit=False
        )
        print("Kết nối MySQL thành công")
        return conn
    except mysql.connector.Error as e:
        print(f"Lỗi kết nối MySQL: {e}")
        raise

get_sqlserver_connection()
get_mysql_connection()