import asyncio
import csv
import os
from datetime import datetime
from telethon import TelegramClient
from telethon.tl.functions.channels import LeaveChannelRequest
from telethon.tl.functions.messages import GetDialogsRequest
from telethon.tl.types import InputPeerEmpty
from colorama import Fore, Style, init

init(autoreset=True)

# Telegram API sozlamalari
api_id = 21818939
api_hash = '00ac557904d0b89458f0b2e720359748'

phones_csv = "phone.csv"
sessions_folder = "sessions"

# Log chiqarish funksiyalari
def log(message, color=Fore.WHITE):
    """Vaqti bilan log chiqarish funksiyasi"""
    print(f"{color}[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {message}{Style.RESET_ALL}")

# Kanallardan va guruhlardan chiqish funksiyasi
async def leave_all_channels(client):
    start_time = datetime.now()  # Boshlanish vaqtini saqlash

    try:
        while True:
            dialogs = await client(GetDialogsRequest(
                offset_date=None,
                offset_id=0,
                offset_peer=InputPeerEmpty(),
                limit=200,  # Har safar 200 ta guruh/kanallarni oladi
                hash=0
            ))
            channels_to_leave = [
                chat for chat in dialogs.chats if getattr(chat, 'megagroup', False) or getattr(chat, 'broadcast', False)
            ]

            if not channels_to_leave:  # Agar chiqadigan kanal yoki guruh topilmasa
                break

            for channel in channels_to_leave:
                try:
                    await client(LeaveChannelRequest(channel))
                    log(f"✅ {channel.title} dan muvaffaqiyatli chiqildi.", Fore.GREEN)
                except Exception as e:
                    log(f"⚠️ {channel.title} dan chiqishda muammo: {e}", Fore.YELLOW)
    
    except Exception as e:
        log(f"❌ Kanallardan chiqishda xatolik: {e}", Fore.RED)
    
    end_time = datetime.now()  # Tugash vaqtini olish
    duration = (end_time - start_time).total_seconds()  # Farkni sekundlarda hisoblash
    log(f"⏳ Kanallardan chiqish vaqti: {duration:.2f} soniya", Fore.CYAN)

# Har bir sessiyani ishlash funksiyasi
async def handle_session(session_name, phone_number):
    client = TelegramClient(session_name, api_id, api_hash)

    try:
        start_time = datetime.now()
        await client.start(phone_number)
        log(f"♻️ Sessiya ochildi: {phone_number}", Fore.BLUE)

        # Kanallardan chiqish
        await leave_all_channels(client)

        await client.disconnect()
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()

        log(f"🔴 {phone_number} sessiyasi yopildi. Ish vaqti: {duration:.2f} soniya", Fore.MAGENTA)

    except Exception as e:
        log(f"❌ {phone_number} bilan bog‘lanishda xatolik: {e}", Fore.RED)

# Asosiy dastur
async def main():
    if not os.path.exists(sessions_folder):
        os.makedirs(sessions_folder)

    if not os.path.exists(phones_csv):
        log(f"❌ '{phones_csv}' CSV fayli topilmadi.", Fore.RED)
        return

    with open(phones_csv, "r") as file:
        reader = csv.reader(file)
        phones = [row[0].strip().lstrip('+') for row in reader]  # "+" belgisini olib tashlash

    if not phones:
        log("⚠️ CSV faylda telefon raqamlari topilmadi.", Fore.YELLOW)
        return

    tasks = []
    for phone in phones:
        session_name = os.path.join(sessions_folder, phone)
        tasks.append(handle_session(session_name, phone))

    await asyncio.gather(*tasks)

if __name__ == '__main__':
    asyncio.run(main())
