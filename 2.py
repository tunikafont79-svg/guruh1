from telethon.sync import TelegramClient
from telethon import utils
import csv
import os

# === Telegram API ma'lumotlari ===
API_ID = 6539950
API_HASH = '111b6f6f44ba09b5858f9fee99a97322'
SESSION_FOLDER = "sessions"
os.makedirs(SESSION_FOLDER, exist_ok=True)

# === Log format funksiyasi ===
def banner(text, char='━'):
    return f"\n{char * 5} {text} {char * 5}"

# === CSV fayldan raqamlarni olish ===
csv_file = "phone.csv"
if not os.path.exists(csv_file):
    print("❌ phone.csv topilmadi! Avval raqamlar ro‘yxatini tayyorlang.")
    exit()

with open(csv_file, "r") as f:
    reader = csv.reader(f)
    phones = [row[0].strip() for row in reader if row]

if not phones:
    print("⚠️ phone.csv bo‘sh! Raqamlar yozilmagan.")
    exit()

# === Tekshiruv boshlanishi ===
print(banner("SESSIONLARNI TEKSHIRISH BOSHLANDI 🔍"))

success = 0
failed = 0
missing = 0

for i, raw_phone in enumerate(phones, 1):
    phone = utils.parse_phone(raw_phone)
    session_file = f"{SESSION_FOLDER}/{phone}.session"
    print(banner(f"{i}. +{phone}"))

    if not os.path.exists(session_file):
        print(f"⚠️ Session mavjud emas: {session_file}")
        missing += 1
        continue

    client = TelegramClient(f"{SESSION_FOLDER}/{phone}", API_ID, API_HASH)

    try:
        client.connect()
        if client.is_user_authorized():
            print(f"✅ Session mavjud va ishlayapti")
            success += 1
        else:
            print(f"❌ Session mavjud, ammo foydalanuvchi login qilinmagan")
            failed += 1
    except Exception as e:
        print(f"❌ Xatolik: {e}")
        failed += 1
    finally:
        client.disconnect()

# === Yakuniy hisobot ===
print(banner("YAKUNI 📊"))
print(f"✅ Ishlayotgan sessionlar: {success} ta")
print(f"❌ Mavjud lekin noto‘g‘ri yoki login qilinmagan: {failed} ta")
print(f"⚠️ Umuman session mavjud emas: {missing} ta")
print(f"📄 Jami raqamlar: {len(phones)} ta")
print(banner("TEKSHIRUV TUGADI ✅", char='='))
