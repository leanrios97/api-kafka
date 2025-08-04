from src.domain.entities.message_entity import MessageEntity
from src.infrastructure.kafka_producer import KafkaProducer
from src.config.settings import Settings

class MessageService: 
    def __init__(self, settings: Settings):
        self.producer = KafkaProducer(settings)

    async def send_message(self, message: MessageEntity):
        await self.producer.send_message(message.model_dump(), "messages")