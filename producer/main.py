from mongo_connection import *
from kafka_publisher import insert_data_to_kafa
import json

def run():
    print_if_heltly()
    try:
        data = loading_data_from_mongo()
        data = json.dumps(data)
        insert_data_to_kafa(data)
    except Exception as e:
        print(f"erorr: {e}")
        






if __name__ == "__main__":
    run()