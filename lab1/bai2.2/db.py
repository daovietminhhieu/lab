import pymysql

def getmysql_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="123456",
        database="shop",
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor
    )