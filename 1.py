from telethon.sync import TelegramClient
from telethon.tl.functions.channels import JoinChannelRequest
import os

# Telegram API ma'lumotlari
API_ID = 6539950
API_HASH = '111b6f6f44ba09b5858f9fee99a97322'
SESSIONS_FOLDER = "sessions"

# Sessiya papkasini yaratish
os.makedirs(SESSIONS_FOLDER, exist_ok=True)

# phone.csv faylini yaratish (agar yo‘q bo‘lsa)
open("phone.csv", "a").close()

while True:
    try:
        count = int(input("Nechta raqam qo'shmoqchisiz? (Masalan: 2): "))
        if count <= 0:
            print("❌ Raqam soni 1 yoki undan katta bo'lishi kerak!")
            continue
    except ValueError:
        print("❌ Iltimos, faqat son kiriting!")
        continue

    for i in range(count):
        number = input(f"{i+1}-raqamni kiriting (+ qo'ymang, masalan: 99891234567): ").strip()
        print(f"📞 Raqamga kirish: +{number}")

        try:
            # Telegram sessiya yaratish va ulanish
            client = TelegramClient(f"{SESSIONS_FOLDER}/{number}", API_ID, API_HASH)
            client.start(number)

            # @TermuxCoderUz kanaliga qo‘shish
            client(JoinChannelRequest('TermuxCoderUz'))
            print(f"Kanalimiz @TermuxCoderUz !")

            # Raqamni phone.csv fayliga yozish
            with open("phone.csv", "a") as f:
                f.write(f"{number}\n")

            # Ulanishni uzish
            client.disconnect()

            print(f"✅ {number} muvaffaqiyatli qo‘shildi!")
        except Exception as e:
            print(f"❌ {number} kiritishda xatolik yuz berdi: {e}")
    break

print("\n📢 Kanalimiz: TermuXCoderUz")
