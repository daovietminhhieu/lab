# config.py
# Kết nối SQL Server bằng Windows Authentication
SQL_SERVER_CONN = "mssql+pyodbc://@localhost/HUMAN_BAITAP?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"


MYSQL_CONN = "mysql+mysqlconnector://root:123456@localhost/Payroll_baitap"