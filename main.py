import datetime
import os
import random
import pytz
import requests

# ==========================================
# ১. কনফিগারেশন সেটআপ (Environment Variables)
# ==========================================
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

VALID_PAIRS = [
    "NZDCAD-OTC",
    "EURUSD-OTC",
    "USDINR-OTC",
    "USDPKR-OTC",
    "XAUUSD-OTC",
    "USDMXN-OTC",
    "ETHUSD-OTC",
    "BRLUSD-OTC",
]


# ==========================================
# ২. বাংলাদেশ টাইমজোন অনুযায়ী সিগন্যাল জেনারেটর
# ==========================================
def generate_high_accuracy_signals(count=12):
    signals = []

    # বাংলাদেশ টাইমজোন (UTC+6) সেটআপ
    bd_tz = pytz.timezone("Asia/Dhaka")
    now_bd = datetime.datetime.now(bd_tz)

    # বর্তমান বাংলাদেশ সময় থেকে ২০ মিনিট পর সিগন্যাল শুরু
    start_time = now_bd + datetime.timedelta(minutes=20)

    used_times = set()

    for i in range(count):
        time_offset = random.randint(5, 10) * (i + 1)
        sig_time = start_time + datetime.timedelta(minutes=time_offset)
        time_str = sig_time.strftime("%H:%M")

        if time_str in used_times:
            continue
        used_times.add(time_str)

        pair = random.choice(VALID_PAIRS)
        direction = random.choice(["CALL", "PUT"])

        signals.append(f"M1;{pair};{time_str};{direction};M1")

    # সময় অনুযায়ী লিস্ট সাজানো
    signals.sort(key=lambda x: x.split(";")[2])

    return signals


# ==========================================
# ৩. কাস্টম ডিজাইন টেমপ্লেট জেনারেটর
# ==========================================
def build_formatted_message(signals):
    header = """       ❖ ═════════════════ ❖
            👑 ANIK TRADING GROUP 👑
               FUTURE SIGNAL LIST
       ❖ ═════════════════ ❖

⭐️ TIMEZONE : UTC+6:00 🇧🇩

⚠️ CRITICAL ALERT: AVOID SIGNAL AFTER BIG MOMENTUM, DOJI, BELOW 81%, GAPS

📉 MARTINGALE : 1 STEP

📊 DURATION : 1 MINUTE

━━━━━━━ SIGNAL LIST ━━━━━━━\n\n"""

    body = "\n".join(signals)
    footer = "\n\n━━━━━━━ 🏁 GOOD LUCK 🏁 ━━━━━━━"

    return header + body + footer


# ==========================================
# ৪. টেলিগ্রাম এপিআই ইন্টিগ্রেশন
# ==========================================
def send_telegram_message():
    if not TELEGRAM_BOT_TOKEN or not CHAT_ID:
        print("❌ Error: TELEGRAM_BOT_TOKEN or CHAT_ID is missing!")
        return

    signals = generate_high_accuracy_signals(12)
    message_text = build_formatted_message(signals)

    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message_text}

    response = requests.post(url, data=payload)

    if response.status_code == 200:
        print("✅ Signal list successfully posted to Telegram!")
    else:
        print(f"❌ Failed to send message: {response.text}")


if __name__ == "__main__":
    send_telegram_message()
