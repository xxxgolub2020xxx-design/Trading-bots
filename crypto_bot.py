import time
from datetime import datetime
import requests
import google.generativeai as genai

TELEGRAM_TOKEN = "9155352771:AAEJ0YceiYsD8lIIz9ehv-fMCmgFCtzrpCM"
CRYPTO_CHAT_ID = "-1005822909266"
GEMINI_API_KEY = "AQ.Ab8RN6ITV2D-2InPwFILS3pd-cpKRiLwNRPMAwsN8QaamfgCAw"

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

CRYPTO_ASSETS = [
    "BTCUSD", "ETHUSD", "BNBUSD", "SOLUSD", "XRPUSD", 
    "ADAUSD", "DOGEUSD", "AVAXUSD", "TRXUSD", "LINKUSD", 
    "TONUSD", "DOTUSD", "MATICUSD", "SHIBUSD", "LTCUSD", 
    "UNIUSD", "BCHUSD", "NEARUSD", "ATOMUSD", "XLMUSD", "XAUUSD"
]

def send_to_crypto_telegram(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": CRYPTO_CHAT_ID, "text": text}
    try:
        requests.post(url, json=payload, timeout=10)
    except Exception as e:
        print("Помилка відправки:", e)

def analyze_crypto(asset):
    prompt = f"""
    Ти професійний крипто-трейдер. Аналізуй актив: {asset}.
    ПРАВИЛА:
    1. Надавай сигнал BUY або SELL ТІЛЬКИ якщо впевненість 70% і вище. Якщо нижча, напиши: "СИГНАЛ ВІДСУТНІЙ".
    2. Вкажи зміну тренду.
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

print(f"--- Сканування крипти: {datetime.now()} ---")
for asset in CRYPTO_ASSETS:
    signal = analyze_crypto(asset)
    if ("BUY" in signal or "SELL" in signal) and "ВІДСУТНІЙ" not in signal:
        send_to_crypto_telegram(signal)
    time.sleep(2)
print("Сканування крипти завершено.")
send_to_crypto_telegram("🔔 Тест зв'язку з GitHub: крипто-бот успішно працює!")
