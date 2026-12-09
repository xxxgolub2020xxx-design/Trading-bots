import requests
from google import genai
import time
from datetime import datetime

TELEGRAM_TOKEN = "9155352771:AAEJ0YceiYsD8lIIz9ehv-fMCmgFCtzrpCM"
SMC_CHAT_ID = "-1006081650130"
GEMINI_API_KEY = "AQ.Ab8RN6JRRAEVt_Avehd_tmVUG-TpdPT8UfRXCo4-3kDUwbDwMQ"

client = genai.Client(api_key=GEMINI_API_KEY)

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
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"Помилка аналізу {asset}: {e}"

print(f"--- Сканування SMC (поріг 65%): {datetime.now()} ---")
for asset in SMC_ASSETS:
    signal = analyze_smc(asset)
    print(f"[{asset}] -> {signal.strip()[:120]}...")
    if ("BUY" in signal or "SELL" in signal) and "ВІДСУТНІЙ" not in signal:
        send_to_smc_telegram(signal)
    time.sleep(2)

print("Сканування SMC завершено.")import requests
from google import genai
import time
from datetime import datetime

TELEGRAM_TOKEN = "9155352771:AAEJ0YceiYsD8lIIz9ehv-fMCmgFCtzrpCM"
SMC_CHAT_ID = "-1006081650130"
GEMINI_API_KEY = "AQ.Ab8RN6JRRAEVt_Avehd_tmVUG-TpdPT8UfRXCo4-3kDUwbDwMQ"

client = genai.Client(api_key=GEMINI_API_KEY)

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
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text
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
