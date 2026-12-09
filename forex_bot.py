import os
import time
from datetime import datetime
import requests
from groq import Groq

TELEGRAM_TOKEN = "9155352771:AAEJ0YceiYsD8lIIz9ehv-fMCmgFCtzrpCM"
FOREX_CHAT_ID = "-1005827616063"
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "").strip()

client = Groq(api_key=GROQ_API_KEY)
MODEL_NAME = "openai/gpt-oss-20b"

FOREX_ASSETS = [
    {"name": "XAU/USD", "fallback_price": 3750.0, "decimals": 3, "step": 3.0},
    {"name": "EUR/USD", "fallback_price": 1.1200, "decimals": 5, "step": 0.0008},
    {"name": "EUR/CAD", "fallback_price": 1.5200, "decimals": 5, "step": 0.0012},
    {"name": "GBP/USD", "fallback_price": 1.2700, "decimals": 5, "step": 0.0008},
]

def get_market_snapshot(asset_cfg):
    name = asset_cfg["name"]
    dec = asset_cfg["decimals"]
    price = asset_cfg["fallback_price"]
    source_note = "резервний рівень"

    try:
        if name == "XAU/USD":
            r = requests.get("https://api.frankfurter.app/latest?from=XAU&to=USD", timeout=8)
            if r.status_code == 200:
                val = r.json().get("rates", {}).get("USD")
                if val and float(val) > 1000:
                    price = float(val)
                    source_note = "frankfurter XAU/USD"
        elif "/" in name:
            base, quote = name.split("/")
            r = requests.get(f"https://api.frankfurter.app/latest?from={base}&to={quote}", timeout=8)
            if r.status_code == 200:
                val = r.json().get("rates", {}).get(quote)
                if val:
                    price = float(val)
                    source_note = f"frankfurter {base}/{quote}"
    except Exception:
        pass

    step = asset_cfg["step"]
    low_zone = round(price - step * 1.5, dec)
    high_zone = round(price + step * 1.5, dec)

    return {
        "price": round(price, dec),
        "low_zone": low_zone,
        "high_zone": high_zone,
        "source_note": source_note,
    }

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

def analyze_forex(asset_cfg, snap):
    name = asset_cfg["name"]
    dec = asset_cfg["decimals"]
    p = snap["price"]
    lo = snap["low_zone"]
    hi = snap["high_zone"]

    prompt = f"""
Ти професійний трейдер. Проаналізуй поточну ринкову ситуацію по інструменту {name}.
Дані графіка / котирувань:
- Поточна ціна: {p:.{dec}f}
- Нижня зона волатильності / підтримки: {lo:.{dec}f}
- Верхня зона волатильності / опору: {hi:.{dec}f}
- Джерело: {snap["source_note"]}

ПРАВИЛА:
1. Надавай сигнал ТІЛЬКИ якщо впевненість >= 65%. Якщо немає чіткого сетапу або впевненість нижча 65% — напиши рівно: СИГНАЛ ВІДСУТНІЙ
2. Вхід, Stop loss (SL), Take profit 1 і Take profit 2 мають бути розраховані навколо поточної ціни {p:.{dec}f} (з точністю до {dec} знаків).
3. Відповідай СТРОГО за шаблоном нижче, без зірочок ** і без зайвих пояснень:

📈 <b>Long {name}</b>

{p:.{dec}f} - {hi:.{dec}f}

📌 Stop loss (SL): {lo:.{dec}f}

• Take profit 1: [ціна_tp1]
• Take profit 2: [ціна_tp2]

Категорія [А або Б]

(Якщо напрямок вниз — використай заголовок 📉 <b>Short {name}</b>, діапазон входу навколо {p:.{dec}f}..{lo:.{dec}f} та SL вище входу).
"""
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.25
        )
        text = response.choices[0].message.content.strip().replace("**", "")
        return text
    except Exception as e:
        return f"Помилка аналізу {name}: {e}"
        print(f"--- Сканування форексу (поріг 65%): {datetime.now()} ---")
for asset_cfg in FOREX_ASSETS:
    snap = get_market_snapshot(asset_cfg)
    signal = analyze_forex(asset_cfg, snap)
    print(f"[{asset_cfg['name']} @ {snap['price']}] -> {signal[:120]}...")
    if ("Long" in signal or "Short" in signal) and "СИГНАЛ ВІДСУТНІЙ" not in signal and "Помилка" not in signal:
        send_to_forex_telegram(signal)
    time.sleep(2)

print("Сканування форексу завершено.")
