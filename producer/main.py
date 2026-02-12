from mongo_connection import *
from kafka_publisher import insert_data_to_kafa
import json
import time

def run():
    print_if_heltly()
    try:
        data = loading_data_from_mongo()
        
        for i in range(0, len(data), 30):
            chunk = data[i : i + 30]

            for item in chunk:
                item = json.dumps(item)
                insert_data_to_kafa(item)

            if i + 30 < len(data):
                    print("i waiting 5 seconds before i do next batch.....")
                    time.sleep(0.5) 

        
    except Exception as e:
        print(f"erorr: {e}")
        






if __name__ == "__main__":
    run()