from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routes import analyze, history, health
import logging
import time

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Создание таблиц в БД
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Translator API",
    description="API для перевода текста с использованием Hugging Face моделей",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Middleware для логирования запросов
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    
    # Логирование входящего запроса
    logger.info(f"Входящий запрос: {request.method} {request.url.path}")
    
    response = await call_next(request)
    
    # Логирование времени выполнения
    process_time = time.time() - start_time
    logger.info(f"Завершен {request.method} {request.url.path} - Время: {process_time:.3f}s")
    
    response.headers["X-Process-Time"] = str(process_time)
    return response

# Подключение роутов
app.include_router(health.router, tags=["Health"])
app.include_router(analyze.router, tags=["Translation"])
app.include_router(history.router, tags=["History"])

@app.on_event("startup")
async def startup_event():
    logger.info("=" * 50)
    logger.info("AI Translator API запущен")
    logger.info("Доступные эндпоинты:")
    logger.info("  - GET  /health")
    logger.info("  - POST /analyze")
    logger.info("  - GET  /history")
    logger.info("  - GET  /history/{id}")
    logger.info("=" * 50)

@app.on_event("shutdown")
async def shutdown_event():
    logger.info("AI Translator API завершает работу")