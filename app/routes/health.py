from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.translator_service import translator_service
from app.schemas import HealthResponse

router = APIRouter()

@router.get("/health", response_model=HealthResponse)
async def health_check(db: Session = Depends(get_db)):
    """Проверка состояния сервиса"""
    db_connected = False
    try:
        # Проверка подключения к БД
        db.execute("SELECT 1")
        db_connected = True
    except Exception as e:
        pass
    
    return HealthResponse(
        status="ok",
        model_loaded=translator_service.is_loaded(),
        database_connected=db_connected
    )