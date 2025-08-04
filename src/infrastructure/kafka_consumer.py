from confluent_kafka import Consumer, KafkaError
from src.config.settings import Settings
import json

def run_consumer():
    settings = Settings()
    consumer = Consumer({
        'bootstrap.servers': settings.kafka_bootstrap_servers,
        'group.id': 'my-group',
        'auto.offset.reset': 'earliest'
    })
    consumer.subscribe([settings.kafka_topic])

    try: 
        while True: 
            msg = consumer.poll(1.0)
            if msg is None: 
                continue
            if msg.error():
                if msg.error().code() == KafkaError._PARTITION_EOF:
                    continue
                else: 
                    print(f"Error: {msg.error()}")
                    break
            
            print(f"Received message: {json.loads(msg.value().decode('utf-8'))}")
    finally:
        consumer.close()

if __name__ == "__main__":
    run_consumer()