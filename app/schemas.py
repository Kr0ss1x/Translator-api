from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class TranslateRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=1000, description="Текст для перевода")
    
    class Config:
        json_schema_extra = {
            "example": {
                "text": "Hello, how are you?"
            }
        }

class TranslateResponse(BaseModel):
    original_text: str
    translated_text: str
    model_name: str

class HistoryItem(BaseModel):
    id: int
    input_text: str
    result_text: str
    model_name: str
    created_at: datetime

class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
    database_connected: bool