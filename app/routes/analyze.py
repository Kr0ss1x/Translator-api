from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.schemas import TranslateRequest, TranslateResponse
from app.database import get_db
from app.models import TranslationRequest
from app.translator_service import translator_service
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/analyze", response_model=TranslateResponse)
async def translate_text(request: TranslateRequest, db: Session = Depends(get_db)):
    """
    Перевод текста с помощью Hugging Face модели
    """
    try:
        # Проверка на пустой текст
        if not request.text or not request.text.strip():
            raise HTTPException(status_code=400, detail="Текст не может быть пустым")
        
        # Перевод текста
        logger.info(f"Получен запрос на перевод: {request.text[:100]}...")
        translated = translator_service.translate(request.text)
        
        # Сохранение в базу данных
        db_request = TranslationRequest(
            input_text=request.text,
            result_text=translated,
            model_name=translator_service.model_name
        )
        db.add(db_request)
        db.commit()
        db.refresh(db_request)
        
        logger.info(f"Запрос сохранен в БД с ID: {db_request.id}")
        
        return TranslateResponse(
            original_text=request.text,
            translated_text=translated,
            model_name=translator_service.model_name
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Ошибка при обработке запроса: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Внутренняя ошибка сервера: {str(e)}")