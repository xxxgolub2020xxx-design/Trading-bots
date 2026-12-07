import time
from datetime import datetime
import requests
import google.generativeai as genai

TELEGRAM_TOKEN = "9155352771:AAEJ0YceiYsD8lIIz9ehv-fMCmgFCtzrpCM"
FOREX_CHAT_ID = "-1005827616063"
GEMINI_API_KEY = "AQ.Ab8RN6ITV2D-2InPwFILS3pd-cpKRiLwNRPMAwsN8QaamfgCAw"

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

FOREX_ASSETS = ["XAUUSD", "EURUSD", "EURCAD"]

def send_to_forex_telegram(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": FOREX_CHAT_ID, "text": text}
    try:
        requests.post(url, json=payload, timeout=10)
    except Exception as e:
        print("Помилка відправки:", e)

def analyze_forex(asset):
    prompt = f"""
    Ти професійний форекс-трейдер. Аналізуй актив: {asset}.
    ПРАВИЛА:
    1. Надавай сигнал BUY або SELL ТІЛЬКИ якщо впевненість 70% і вище. Якщо нижча, напиши: "СИГНАЛ ВІДСУТНІЙ".
    2. Вкажи зміну тренду або відкриття сесії.
    Формат:
    Інструмент: {asset}
    Тренд: ...
    Напрямок: BUY / SELL / ВІДСУТНІЙ
    Впевненість: XX%
    Вхід: ...
    Take Profit: ...
    Stop Loss: ...
    """
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Помилка аналізу {asset}: {e}"

print(f"--- Сканування форексу: {datetime.now()} ---")
for asset in FOREX_ASSETS:
    signal = analyze_forex(asset)
    if ("BUY" in signal or "SELL" in signal) and "ВІДСУТНІЙ" not in signal:
        send_to_forex_telegram(signal)
    time.sleep(2)
print("Сканування форексу завершено.")
send_to_forex_telegram("🔔 Тест зв'язку з GitHub: форекс-бот успішно працює!")
