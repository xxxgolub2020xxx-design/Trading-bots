import requests
from groq import Groq
import time
from datetime import datetime

TELEGRAM_TOKEN = "9155352771:AAEJ0YceiYsD8lIIz9ehv-fMCmgFCtzrpCM"
SMC_CHAT_ID = "-1006081650130"
GROQ_API_KEY = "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"

client = Groq(api_key=GROQ_API_KEY)
MODEL_NAME = "llama-3.1-8b-instant"

SMC_ASSETS = ["XAUUSD (Gold)", "EURUSD", "BTCUSDT", "ETHUSDT"]

def send_to_smc_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": SMC_CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    try:
        res = requests.post(url, json=payload, timeout=10)
        print(f"Telegram статус: {res.status_code}")
    except Exception as e:
        print(f"Помилка відправки в Telegram: {e}")

def analyze_smc(asset):
    prompt = f"""
Ти інституційний трейдер, що працює за концепцією Smart Money (SMC) та Price Action (FVG, Order Blocks, зняття ліквідності EQH/EQL).
Аналізуй актив: {asset}.
ПРАВИЛА:
1. Давай сигнал BUY або SELL ТІЛЬКИ за наявності SMC-факторів і впевненості 65% і вище. Якщо немає — пиши: "СИГНАЛ ВІДСУТНІЙ".
Формат:
🎯 SMC Сетап: {asset}
📊 Структура (BOS/CHoCH): ...
💧 Зона (FVG / OB): ...
📈 Напрямок: BUY / SELL / ВІДСУТНІЙ
🔥 Впевненість: XX%
💰 Вхід: ...
✅ Take Profit: ...
🛑 Stop Loss: ...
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

print(f"--- Сканування SMC (поріг 65%): {datetime.now()} ---")
for asset in SMC_ASSETS:
    signal = analyze_smc(asset)
    print(f"[{asset}] -> {signal.strip()[:120]}...")
    if ("BUY" in signal or "SELL" in signal) and "ВІДСУТНІЙ" not in signal:
        send_to_smc_telegram(signal)
    time.sleep(2)

print("Сканування SMC завершено.")
