from pydantic import BaseModel

class MessageEntity(BaseModel):
    content: str 