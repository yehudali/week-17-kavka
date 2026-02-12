import os
import mysql.connector


def get_conn_to_mysql():
    connection = mysql.connector.connect(
        host=os.getenv('MYSQL_HOST', 'mysql'),
        port=int(os.getenv('MYSQL_PORT', 3306)),
        user=os.getenv('MYSQL_USER', 'root'),
        password=os.getenv('MYSQL_PASSWORD', 'root123'),
        database=os.getenv('MYSQL_NAME', 'test_db')
    )
    return connection


def creat_table_if_not_exist(conn, cursor):
    try:
        cursor.execute("CREATE DATABASE IF NOT EXISTS test_db")
        conn.commit()
        print("crating databse test_db 👍" )
    except Exception as e:
        print(e)

def create_tablse(conn, cursor):
    try:
        cursor.execute(
            '''
CREATE TABLE customers (
    
    customerNumber  PRIMARY KEY,
    customerName VARCHAR(50),
    contactLastName VARCHAR(50),
    contactFirstName VARCHAR(50),
    phone VARCHAR(50),
    addressLine1 VARCHAR(50),
    addressLine2 VARCHAR(50),
    city VARCHAR(50),
    state VARCHAR(50),
    postalCode VARCHAR(50)
    country VARCHAR(50),
    salesRepEmployeeNumber int,
    creditLimit VARCHAR(50));
'''
        )

        conn.commit()
        cursor.execute('''
                       CREATE TABLE orders (
                       orderNumber PRIMARY KEY,
                       orderDate TIMESTAMP,
                       requiredDate
                       shippedDate
                       status VARCHAR(50),
                       comments VARCHAR(50),
                       customerNumber int);
                       ''')
        conn.commit()
        

    except Exception as e:
        print(e)
