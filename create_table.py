import mysql.connector as mydbconnection
from mysql.connector import Error

def connect():
    conn = None
    try:
        conn = mydbconnection.connect(
            host='localhost',        # add host (important)
            database='userdb',
            user='root',
            password='password'
        )

        if conn.is_connected():
            print("Connected to MySQL")

            cursor = conn.cursor()

            myQuery2 = """
            CREATE TABLE laptop (
                Id INT NOT NULL,
                Name VARCHAR(250) NOT NULL,
                Price DECIMAL(10,2) NOT NULL,
                Purchase_date DATE NOT NULL
            )
            """

            cursor.execute(myQuery2)
            conn.commit()

            print("Table created successfully")

    except Error as e:
        print(f"Error: {e}")

    finally:
        if conn is not None and conn.is_connected():
            conn.close()
            print('Connection closed')


# 🔥 call the function
connect() 