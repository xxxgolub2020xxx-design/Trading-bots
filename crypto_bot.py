import requests
from groq import Groq
import time
from datetime import datetime

TELEGRAM_TOKEN = "9155352771:AAEJ0YceiYsD8lIIz9ehv-fMCmgFCtzrpCM"
CRYPTO_CHAT_ID = "-1005822909266"
GROQ_API_KEY = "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"

client = Groq(api_key=GROQ_API_KEY)
MODEL_NAME = "llama-3.1-8b-instant"

CRYPTO_ASSETS = [
    "BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT", "ADAUSDT",
    "DOGEUSDT", "AVAXUSDT", "LINKUSDT", "DOTUSDT", "MATICUSDT"
]

def send_to_crypto_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": CRYPTO_CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    try:
        res = requests.post(url, json=payload, timeout=10)
        print(f"Telegram статус: {res.status_code}")
    except Exception as e:
        print(f"Помилка відправки в Telegram: {e}")

def analyze_crypto(asset):
    prompt = f"""
Ти професійний крипто-трейдер. Аналізуй актив: {asset}.
ПРАВИЛА:
1. Надавай сигнал BUY або SELL ТІЛЬКИ якщо впевненість 65% і вище. Якщо нижча, напиши: "СИГНАЛ ВІДСУТНІЙ".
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
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Помилка аналізу {asset}: {e}"

print(f"--- Сканування крипти (поріг 65%): {datetime.now()} ---")
for asset in CRYPTO_ASSETS:
    signal = analyze_crypto(asset)
    print(f"[{asset}] -> {signal.strip()[:120]}...")
    if ("BUY" in signal or "SELL" in signal) and "ВІДСУТНІЙ" not in signal:
        send_to_crypto_telegram(signal)
    time.sleep(2)

print("Сканування крипти завершено.")
