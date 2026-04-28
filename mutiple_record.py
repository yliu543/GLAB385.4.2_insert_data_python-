import mysql.connector as mydbconnection 
from mysql.connector import Error

def connect():
    conn = None
    try:
        conn = mydbconnection.connect(
            host = 'localhost',
            database='userdb',
            user = 'root',
            password='password'
        )
        print('connect to sql db')
        
        # Query and values
        mySql_insert_query = """INSERT INTO Laptop (Id, Name, Price, Purchase_date) 
                           VALUES (%s, %s, %s, %s) """

        records_to_insert = [(4, 'HP Pavilion Power', 1999, '2019-01-11'),
                         (5, 'MSI WS75 9TL-496', 5799, '2019-02-27'),
                         (6, 'Microsoft Surface', 2330, '2019-07-23')]
        
        
        cursor = conn.cursor()
        # Execute query
        cursor.executemany(mySql_insert_query, records_to_insert)

        # Commit changes to DB
        conn.commit()
        print(cursor.rowcount, "✅ Record inserted successfully into Laptop Table")

        cursor.close()

        
        
    except Error as e:
        print(f'❌ Error: {e}')

    finally:
        # Close Connection
        if conn is not None and conn.is_connected():
            conn.close()
            print('🛑 Db connection closed')


if __name__ == '__main__':
    connect()