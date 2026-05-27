from transformers import pipeline
import logging
import os
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

class TranslatorService:
    def __init__(self):
        self.model_name = os.getenv("HF_MODEL_NAME", "Helsinki-NLP/opus-mt-en-ru")
        self.translator = None
        self.load_model()
    
    def load_model(self):
        """Загрузка модели перевода"""
        try:
            logger.info(f"Загрузка модели {self.model_name}...")
            self.translator = pipeline("translation", model=self.model_name)
            logger.info("Модель успешно загружена")
        except Exception as e:
            logger.error(f"Ошибка загрузки модели: {str(e)}")
            raise
    
    def translate(self, text: str) -> str:
        """Перевод текста"""
        if not self.translator:
            raise Exception("Модель перевода не загружена")
        
        try:
            result = self.translator(text, max_length=512)
            translated_text = result[0]['translation_text']
            logger.info(f"Успешный перевод: {text[:50]}... -> {translated_text[:50]}...")
            return translated_text
        except Exception as e:
            logger.error(f"Ошибка при переводе: {str(e)}")
            raise
    
    def is_loaded(self) -> bool:
        return self.translator is not None

# Создание глобального экземпляра сервиса
translator_service = TranslatorService()