import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="studentManagementDB"
)

cursor = conn.cursor()

print("Database Connected Successfully!")