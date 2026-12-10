import mysql.connector

def talk():
    conn=mysql.connector.connect(
        host = 'localhost',
        port=3306,
        user='root',
        password='root',
        database='dept1')
    if conn.is_connected():
        print("connection is successful")
        return conn
    else:
        return 'try again..'
    
print(talk())