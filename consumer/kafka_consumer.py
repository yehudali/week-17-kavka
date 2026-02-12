import  os
import json

from confluent_kafka import Consumer


KAFKA_BOOTSTRAP_SERVERS = str(os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092'))

conf:dict = {'bootstrap.servers':KAFKA_BOOTSTRAP_SERVERS,
             "group.id": "test_group",
    "auto.offset.reset": "earliest"}


consumer = Consumer(conf)

consumer.subscribe(['data'])

def pull_data_m_kafka():
    consumer.poll()
    while True:
        msg = consumer.poll(1.0)
        if msg is None:
            continue
        if msg.error():
            print(f'erorr: {msg.error()}')
        
        value = msg.value().decode() # type: ignore
        json_value = json.loads(value)
        return json_value

