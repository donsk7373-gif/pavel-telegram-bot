import requests
import time

# ВСТАВЬТЕ ВАШ ТОКЕН ОТ @BotFather СЮДА (получите в Telegram)
BOT_TOKEN = "8784878359:AAEYqV7XnJRNsmF0N7q2mTyRvMc9g6xtS_o"

# Данные Павла
PAVEL = {
    "vk": "https://vk.com/id859582697",
    "instagram": "pavel189458",
    "telegram": "@PavelDon73",
    "price_from": "300",
    "services": ["фотосессии", "монтаж видео", "свадьбы"]
}

def get_reply(message):
    msg = message.lower()
    
    if any(word in msg for word in ["цена", "сколько", "стоимость", "деньги", "рублей"]):
        return f"💰 Цены на услуги от {PAVEL['price_from']} рублей. Точная стоимость зависит от задачи.\n\nНапишите, что вам нужно, и я назову цену!"
    
    if any(word in msg for word in ["портфолио", "пример", "посмотреть", "работы", "фото", "видео"]):
        return f"🎬 Мои работы:\n📸 Instagram: {PAVEL['instagram']}\n📱 VK: {PAVEL['vk']}\n\nПодписывайтесь, там много примеров!"
    
    if any(word in msg for word in ["заказ", "хочу", "запись", "забронировать", "снять"]):
        return f"✅ Отлично! Я помогу вам с заказом.\n\n📝 Напишите:\n1. Ваше имя\n2. Что нужно (фото/видео/свадьба)\n3. Желаемая дата\n4. Ваш телефон\n\n📱 Я свяжусь с вами в Telegram: {PAVEL['telegram']}"
    
    if "свадьб" in msg:
        return f"💒 Свадебная съёмка — моё любимое направление!\n\n📸 Фото + 🎥 Видео от {PAVEL['price_from']} рублей.\n\nПосмотрите примеры в Instagram: {PAVEL['instagram']}\n\nНапишите дату свадьбы для расчёта точной цены!"
    
    if "фотосесс" in msg or "фотограф" in msg:
        return f"📸 Фотосессия — от {PAVEL['price_from']} рублей.\n\nВарианты:\n• Портретная\n• Семейная\n• Творческая\n• Love story\n\nНапишите, что вас интересует!"
    
    if "монтаж" in msg or "видео" in msg:
        return f"🎬 Монтаж видео — от {PAVEL['price_from']} рублей.\n\nМонтирую:\n• Свадебные видео\n• Ролики для соцсетей\n• Клипы\n• Рекламу\n\nПрисылайте исходники — сделаю красиво!"
    
    if any(word in msg for word in ["привет", "здравствуй", "добрый", "hi", "hello"]):
        return f"👋 Привет! Я Павел — фотограф и видеомонтажёр.\n\n📸 Услуги: фотосессии, монтаж видео, свадьбы\n💰 Цены от {PAVEL['price_from']} рублей\n📱 Работаю 24/7\n\nЧто вас интересует?"
    
    return f"📷 Спасибо за сообщение! Я Павел, занимаюсь фото и видео.\n\n📸 Услуги: {', '.join(PAVEL['services'])}\n💰 Цены от {PAVEL['price_from']} рублей\n\nПосмотреть работы: {PAVEL['instagram']}\nСвязаться: {PAVEL['telegram']}\n\nНапишите 'цены', 'портфолио' или 'заказ'!"

def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    try:
        requests.post(url, json={"chat_id": chat_id, "text": text}, timeout=5)
    except:
        pass

def get_updates(offset=None):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"
    try:
        response = requests.get(url, params={"timeout": 30, "offset": offset}, timeout=35)
        return response.json().get("result", [])
    except:
        return []

print("🤖 Бот PavelPhoto запущен!")
print(f"📸 Услуги: фотосессии, монтаж, свадьбы")
print(f"💰 Цены от {PAVEL['price_from']} рублей")
print("⏰ Работаю 24/7")
print("")
print("👉 Напишите боту в Telegram любое сообщение для теста")
print("")

last_id = None
while True:
    try:
        updates = get_updates(last_id)
        for update in updates:
            last_id = update["update_id"] + 1
            chat_id = update["message"]["chat"]["id"]
            text = update["message"].get("text", "")
            reply = get_reply(text)
            send_message(chat_id, reply)
            print(f"👤 {text[:50]} -> 🤖 {reply[:50]}...")
        time.sleep(1)
    except Exception as e:
        print(f"Ошибка: {e}")
        time.sleep(5)