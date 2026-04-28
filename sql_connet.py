

import mysql.connector

# Create connection
conn = mysql.connector.connect(
    host="localhost",        # or your DB host (e.g., AWS RDS endpoint)
    user="root",             # your MySQL username
    password="password",
    database="classicmodels"  # optional but recommended
)

# Check connection
if conn.is_connected():
    print("Connected to MySQL")


    
cursor = conn.cursor()

cursor.execute("SELECT * FROM orders")

for row in cursor.fetchall():
    print(row)