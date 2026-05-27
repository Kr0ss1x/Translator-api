from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import TranslationRequest
from app.schemas import HistoryItem
from typing import List

router = APIRouter()

@router.get("/history", response_model=List[HistoryItem])
async def get_history(db: Session = Depends(get_db)):
    """Получение последних 20 запросов"""
    try:
        history = db.query(TranslationRequest)\
            .order_by(TranslationRequest.created_at.desc())\
            .limit(20)\
            .all()
        return history
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка получения истории: {str(e)}")

@router.get("/history/{request_id}", response_model=HistoryItem)
async def get_history_item(request_id: int, db: Session = Depends(get_db)):
    """Получение конкретного запроса по ID"""
    try:
        item = db.query(TranslationRequest).filter(TranslationRequest.id == request_id).first()
        if not item:
            raise HTTPException(status_code=404, detail=f"Запрос с ID {request_id} не найден")
        return item
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка получения записи: {str(e)}")