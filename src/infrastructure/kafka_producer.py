from confluent_kafka import Producer
from src.config.settings import Settings
import json

class KafkaProducer: 
    def __init__(self, settings = Settings):
        self.producer = Producer({
            'bootstrap.servers': settings.kafka_bootstrap_servers
        })
        self.topic = settings.kafka_topic
    
    async def send_message(self, message: dict, topic: str):
        self.producer.produce(topic, value=json.dumps(message).encode('utf-8'))
        self.producer.flush()

    