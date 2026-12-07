import requests
import google.generativeai as genai
import time
from datetime import datetime

# Настройки Telegram и Gemini
TELEGRAM_TOKEN = "9155352771:AAEJ0YceiYsD8lIIz9ehv-fMCmgFCtzrpCM"
SMC_CHAT_ID = "-1006081650130"
GEMINI_API_KEY = "AQ.Ab8RN6ITV2D-2InPwFILS3pd-cpKRiLwNRPMAwsN8QaamfgCAw"

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# Основные активы для анализа по стратегии Smart Money (SMC)
SMC_ASSETS = [
    "XAUUSD (Gold)", "EURUSD", "GBPUSD", "EURCAD",
    "BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT"
]

def send_to_smc_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": SMC_CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    try:
        requests.post(url, json=payload, timeout=10)
    except Exception as e:
        print(f"Ошибка отправки в Telegram: {e}")

def analyze_smc(asset):
    prompt = f"""
Ты институциональный трейдер, работающий строго по концепции Smart Money (SMC) и Price Action (инструменты Money Hunter / Smart Point).
Проанализируй актив: {asset}.

КРИТЕРИИ ПОИСКА СДЕЛКИ (SMC):
1. Поиск зон имбаланса (Fair Value Gap / FVG) и ордер-блоков (Order Block / SCOB).
2. Проверка снятия ликвидности (Liquidity Sweep) за уровнями равных максимумов/минимумов (EQH/EQL) или максимумов/минимумов предыдущего дня (PDH/PDL).
3. Подтверждение слома рыночной структуры (CHoCH / BOS).
4. Давай сигнал BUY или SELL ТОЛЬКО при совпадении минимум двух SMC-факторов и уверенности 75% и выше. Если идеальной точки входа нет — пиши строго: "СИГНАЛ ОТСУТСТВУЕТ".

Формат ответа (строго придерживайся шаблона):
🎯 <b>SMC Сетап:</b> {asset}
📊 <b>Структура / Слом (BOS/CHoCH):</b> ...
💧 <b>Ликвидность / Зона (FVG / OB):</b> ...
📈 <b>Направление:</b> BUY / SELL / ОТСУТСТВУЕТ
🔥 <b>Уверенность:</b> XX%
💰 <b>Вход (POI):</b> ...
✅ <b>Take Profit:</b> ...
🛑 <b>Stop Loss:</b> ...
"""
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Ошибка анализа {asset}: {e}"

print(f"--- Запуск SMC-сканера ({datetime.now()}) ---")
for asset in SMC_ASSETS:
    signal = analyze_smc(asset)
    if ("BUY" in signal or "SELL" in signal) and "ОТСУТСТВУЕТ" not in signal:
        send_to_smc_telegram(signal)
    time.sleep(2)

print("Сканирование SMC завершено.")
send_to_smc_telegram("🔔 Тест связи: SMC-бот успешно подключен к каналу Smart Maney!")
