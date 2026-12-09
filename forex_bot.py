import requests
from google import genai
import time
from datetime import datetime

TELEGRAM_TOKEN = "9155352771:AAEJ0YceiYsD8lIIz9ehv-fMCmgFCtzrpCM"
FOREX_CHAT_ID = "-1005827616063"
GEMINI_API_KEY = "AQ.Ab8RN6KrIC7UL0dbOrruGqXM8l5ROXlA1PS2b9lAVct2AJaktA"

client = genai.Client(api_key=GEMINI_API_KEY)

FOREX_ASSETS = ["XAUUSD (Gold)", "EURUSD", "EURCAD", "GBPUSD"]

def send_to_forex_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": FOREX_CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    try:
        res = requests.post(url, json=payload, timeout=10)
        print(f"Telegram статус: {res.status_code}")
    except Exception as e:
        print(f"Помилка відправки в Telegram: {e}")

def analyze_forex(asset):
    prompt = f"""
Ти професійний форекс-трейдер (золото та валюти). Аналізуй актив: {asset}.
ПРАВИЛА:
1. Надавай сигнал BUY або SELL ТІЛЬКИ якщо впевненість 65% і вище. Якщо нижча, напиши: "СИГНАЛ ВІДСУТНІЙ".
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
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"Помилка аналізу {asset}: {e}"

print(f"--- Сканування форексу (поріг 65%): {datetime.now()} ---")
for asset in FOREX_ASSETS:
    signal = analyze_forex(asset)
    print(f"[{asset}] -> {signal.strip()[:120]}...")
    if ("BUY" in signal or "SELL" in signal) and "ВІДСУТНІЙ" not in signal:
        send_to_forex_telegram(signal)
    time.sleep(2)

print("Сканування форексу завершено.")
