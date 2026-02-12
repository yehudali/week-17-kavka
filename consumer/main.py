from mysql_connection import *
from kafka_consumer import *
def run():
    try:
        conn = get_conn_to_mysql()
        cursor = conn.cursor(dictionary=True)
        if conn.is_connected():
            print("dhe comnnection to MYSQL successfully:V")
        
        creat_table_if_not_exist(conn, cursor)
        create_tablse(conn, cursor)
        data=pull_data_m_kafka()



        conn.close()
    except Exception as e:
        print(e)

    finally:
        pass
        






if __name__ == "__main__":
    run()