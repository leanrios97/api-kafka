from fastapi import APIRouter, Depends
from src.application.message_service import MessageService
from src.domain.entities.message_entity import MessageEntity
from src.config.settings import Settings

router = APIRouter()

def get_message_service():
    settings = Settings()
    return MessageService(settings)

@router.post("/", response_model=MessageEntity)
async def send_message(message: MessageEntity,
                       service: MessageService = Depends(get_message_service)
                       ):
    await service.send_message(message)
    return message