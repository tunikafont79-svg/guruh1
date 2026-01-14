import asyncio
import os
import csv
from datetime import datetime
from telethon import TelegramClient
from telethon.errors import FloodWaitError
from telethon.tl.functions.channels import (
    CreateChannelRequest,
    EditAdminRequest,
    InviteToChannelRequest,
    TogglePreHistoryHiddenRequest
)
from telethon.tl.types import ChatAdminRights
from colorama import Fore, Style, init

# === RANGLI LOG UCHUN ===
init(autoreset=True)

# === TELEGRAM API MA'LUMOTLARI ===
api_id = 21818939
api_hash = '00ac557904d0b89458f0b2e720359748'

# === SOZLAMALAR ===
phones_csv = "phone.csv"
sessions_folder = "sessions"
bots_to_add = []
other_admin_username = ""  # ishonchli odamning username'i @siz

# === O‘ZBEK OYLAR NOMI ===
ozbek_months = {
    "January": "Yanvar", "February": "Fevral", "March": "Mart", "April": "Aprel",
    "May": "May", "June": "Iyun", "July": "Iyul", "August": "Avgust",
    "September": "Sentabr", "October": "Oktabr", "November": "Noyabr", "December": "Dekabr"
}

# === LOG FUNKSIYASI ===
def log(message, color=Fore.WHITE):
    print(f"{color}[{datetime.now().strftime('%H:%M:%S')}] {message}{Style.RESET_ALL}")

# === GURUH YARATISH ===
async def create_group_with_bots(client, index):
    today = datetime.now()
    day = today.day
    month_en = today.strftime('%B')
    month_uz = ozbek_months.get(month_en, month_en)
    year = today.year

    group_name = f"gr {day} {month_uz.lower()} {str(year)[2:]} #{index}"
    group_about = f"Ochildi {day} {month_uz} {year} yil"

    try:
        # Supergroup yaratish
        result = await client(CreateChannelRequest(
            title=group_name,
            about=group_about,
            megagroup=True
        ))

        chat = result.chats[0]
        chat_id = chat.id
        log(f"📦 Guruh yaratildi: {group_name}", Fore.GREEN)
        log(f"📝 Tavsif qo‘shildi: {group_about}", Fore.CYAN)

        # Chat tarixini ko‘rsatish
        try:
            await client(TogglePreHistoryHiddenRequest(
                channel=chat,
                enabled=False
            ))
            log(f"📖 Chat tarixi ko‘rinadigan qilindi", Fore.CYAN)
        except Exception as e:
            if "wasn't modified" not in str(e):
                log(f"⚠️ Chat tarixini o‘zgartirishda xatolik: {e}", Fore.YELLOW)

        # Botlarni qo‘shish va admin qilish
        for bot_username in bots_to_add:
            try:
                entity = await client.get_entity(bot_username)

                await client(InviteToChannelRequest(
                    channel=chat,
                    users=[entity]
                ))

                rights = ChatAdminRights(
                    post_messages=True,
                    add_admins=False,
                    invite_users=True,
                    change_info=False,
                    ban_users=False,
                    delete_messages=True,
                    pin_messages=True,
                    edit_messages=False,
                    manage_call=True,
                    anonymous=False
                )

                await client(EditAdminRequest(
                    channel=chat_id,
                    user_id=entity,
                    admin_rights=rights,
                    rank="PostMan"
                ))

                log(f"🤖 {bot_username} qo‘shildi va admin qilindi", Fore.YELLOW)

            except Exception as e:
                log(f"⚠️ Bot {bot_username} qo‘shilmadi: {e}", Fore.RED)

        # === ISHONCHLI ODAMNI HAM QO‘SHISH VA FULL ADMIN QILISH ===
        if other_admin_username:
            try:
                entity = await client.get_entity(other_admin_username)

                await client(InviteToChannelRequest(
                    channel=chat,
                    users=[entity]
                ))

                full_rights = ChatAdminRights(
                    post_messages=True,
                    add_admins=True,
                    invite_users=True,
                    change_info=True,
                    ban_users=True,
                    delete_messages=True,
                    pin_messages=True,
                    edit_messages=True,
                    manage_call=True,
                    anonymous=False
                )

                await client(EditAdminRequest(
                    channel=chat_id,
                    user_id=entity,
                    admin_rights=full_rights,
                    rank="Voris"
                ))

                log(f"✅ {other_admin_username} qo‘shildi va VORIS qilindi (to‘liq huquqlar bilan)", Fore.LIGHTGREEN_EX)

            except Exception as e:
                log(f"⚠️ @{other_admin_username} ni qo‘shishda xatolik: {e}", Fore.RED)

    except FloodWaitError as e:
        log(f"🛑 FLOOD_WAIT: {e.seconds} sekund kutish kerak! Raqam SKIP qilinadi.", Fore.RED)
        raise e
    except Exception as e:
        log(f"❌ Guruh yaratishda xatolik: {e}", Fore.RED)

# === SESSIYA ISHLATISH ===
async def handle_session(session_name, phone_number):
    client = TelegramClient(session_name, api_id, api_hash)

    try:
        await client.start(phone_number)
        log(f"📲 Sessiya ochildi: {phone_number}", Fore.BLUE)

        for i in range(1, 51):
            try:
                await create_group_with_bots(client, i)
                await asyncio.sleep(1.5)
            except FloodWaitError:
                log(f"⚠️ {phone_number} raqam uchun limitga tushdi. Sessiya to‘xtatildi.", Fore.LIGHTRED_EX)
                break

        await client.disconnect()
        log(f"🔒 Sessiya yopildi: {phone_number}", Fore.MAGENTA)

    except Exception as e:
        log(f"❌ Sessiyada xatolik ({phone_number}): {e}", Fore.RED)

# === ASOSIY DASTUR ===
async def main():
    global bots_to_add
    global other_admin_username

    # Postman botlar soni
    while True:
        try:
            num_bots = int(input("📌 Nechta Postman bot qo‘shmoqchisiz? (1 yoki 2): "))
            if num_bots not in [1, 2]:
                print("❌ Faqat 1 yoki 2 bo‘lishi mumkin!")
                continue
            break
        except ValueError:
            print("❌ Raqam kiriting!")

    bots_to_add = []
    for i in range(num_bots):
        bot_username = input(f"🤖 {i+1}-Postman bot username (@siz): ").strip().lstrip('@')
        if not bot_username:
            print("❌ Bo‘sh bo‘lishi mumkin emas!")
            return
        bots_to_add.append(bot_username)

    # Voris soni
    while True:
        try:
            num_voris = int(input("👤 Nechta Voris qo‘shmoqchisiz? (0 yoki 1): "))
            if num_voris not in [0, 1]:
                print("❌ Faqat 0 yoki 1 bo‘lishi mumkin!")
                continue
            break
        except ValueError:
            print("❌ Raqam kiriting!")

    if num_voris == 1:
        other_admin_username = input("👤 Voris username (@siz): ").strip().lstrip('@')
        if not other_admin_username:
            print("❌ Bo‘sh bo‘lishi mumkin emas!")
            return
    else:
        other_admin_username = ""

    if not os.path.exists(sessions_folder):
        os.makedirs(sessions_folder)

    if not os.path.exists(phones_csv):
        log(f"❌ '{phones_csv}' topilmadi!", Fore.RED)
        return

    with open(phones_csv, "r") as file:
        reader = csv.reader(file)
        phones = [row[0].strip().lstrip('+') for row in reader if row]

    if not phones:
        log("⚠️ CSV faylda hech qanday raqam topilmadi!", Fore.YELLOW)
        return

    for phone in phones:
        session_path = os.path.join(sessions_folder, phone)
        log(f"Kanalimiz      @TermuxCoderUz\n\nKodni sotgan kot bolsin\n\n🚀 Ish boshlandi: {phone}", Fore.WHITE)
        await handle_session(session_path, phone)
        log(f"⏭ Keyingi raqamga o‘tamiz...\n", Fore.LIGHTBLACK_EX)
        await asyncio.sleep(3)

if __name__ == "__main__":
    asyncio.run(main())
