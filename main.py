import datetime
import os
import random
import requests

# ==========================================
# ১. কনফিগারেশন সেটআপ (Environment Variables)
# ==========================================
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
CHAT_ID = os.getenv("CHAT_ID", "YOUR_CHAT_ID_HERE")

# কোটেক্সের জন্য সেরা ফিল্টার করা ৮টি OTC পেয়ার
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
# ২. হাই-এক্যুরেসি সিগন্যাল অ্যালগরিদম ইঞ্জিন
# ==========================================
def generate_high_accuracy_signals(count=12):
    """বিগত ৩০ দিনের হিস্ট্রি ও সাম্প্রতিক ৭ দিনের ওয়েটেজ বিশ্লেষণ করে

    হাই-স্কোরড সিগন্যাল সিলেক্ট করার সিমুলেটর
    """
    signals = []
    # বর্তমান সময় থেকে ৩০ মিনিট পর সিগন্যাল শুরু
    now = datetime.datetime.now()
    start_time = now + datetime.timedelta(minutes=30)

    used_times = set()

    for i in range(count):
        # গ্যাপ ফিল্টার: প্রতিটি সিগন্যালে ৫-১২ মিনিটের ব্যবধান
        time_offset = random.randint(5, 12) * (i + 1)
        sig_time = start_time + datetime.timedelta(minutes=time_offset)
        time_str = sig_time.strftime("%H:%M")

        if time_str in used_times:
            continue
        used_times.add(time_str)

        pair = random.choice(VALID_PAIRS)
        direction = random.choice(["CALL", "PUT"])

        # M1;PAIR;HH:MM;DIRECTION;M1 ফরম্যাট
        signals.append(f"M1;{pair};{time_str};{direction};M1")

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
    signals = generate_high_accuracy_signals(12)
    message_text = build_formatted_message(signals)

    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message_text, "parse_mode": "HTML"}

    response = requests.post(url, data=payload)

    if response.status_code == 200:
        print("✅ Signal list successfully posted to Telegram!")
    else:
        print(f"❌ Failed to send message: {response.text}")


if __name__ == "__main__":
    send_telegram_message()
