import os
from confluent_kafka import Producer

KAFKA_BOOTSTRAP_SERVERS = str(os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'kafka:9092'))

conf:dict = {'bootstrap.servers':KAFKA_BOOTSTRAP_SERVERS}

producer = Producer(conf)

def delivery_report(err, msg):
    if err:
        print(f"X Delivery failed: {err}")
        
    else:
        print(f"V Delivered {msg.value().decode('utf-8')}")
        print(f"V to {msg.topic()} : partition {msg.partition()} : at offset {msg.offset()}")
        
def insert_data_to_kafa(data:str):
    topic:str = "data"
    bin_user_data = data.encode()
    try:
        producer.produce(
            topic,
            bin_user_data,
            callback=delivery_report
            )
        producer.flush()
      
    except Exception as e:
        print(f"Error sending to Kafka: {e}")
        raise e