import os
import time
import requests
import logging

# Настройка логирования
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

# Конфигурация
BOT_TOKEN = os.getenv('BOT_TOKEN')
CHANNEL_ID = os.getenv('CHANNEL_ID')
INTERVAL = 30 * 60  # 30 минут в секундах

def send_news():
    """Отправляет одну новость в канал"""
    try:
        # Ваши данные новости (замените на реальные)
        news_data = {
            'russian': 'Ваш текст новости на русском',
            'english': 'Your news text in English'
        }
        
        # Формируем сообщение
        message = f"""📰 **Новость**

🇷🇺 {news_data['russian']}

🇬🇧 {news_data['english']}"""
        
        # Отправляем в Telegram
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        data = {
            'chat_id': CHANNEL_ID,
            'text': message,
            'parse_mode': 'Markdown'
        }
        
        response = requests.post(url, json=data)
        
        if response.status_code == 200:
            logging.info("✅ Новость отправлена")
            return True
        else:
            logging.error(f"❌ Ошибка: {response.status_code}")
            return False
            
    except Exception as e:
        logging.error(f"💥 Ошибка: {e}")
        return False

def main():
    """Основной цикл"""
    logging.info("🚀 Бот запущен! Интервал: 30 минут")
    
    # Счетчик для отслеживания
    counter = 0
    
    while True:
        counter += 1
        logging.info(f"🔁 Итерация #{counter}")
        
        # Пытаемся отправить новость
        success = send_news()
        
        if success:
            logging.info(f"✅ Успешно. Ждем {INTERVAL} секунд...")
        else:
            logging.info(f"⚠️ Была ошибка, но ждем {INTERVAL} секунд...")
        
        # Ждем 30 минут
        time.sleep(INTERVAL)

if __name__ == "__main__":
    main()
