import os
import asyncio
import csv
import random
import configparser
import glob
import argparse
import sys
import subprocess
import re
import requests
import datetime
from time import sleep
from colorama import Fore, Back, Style, init
from telethon import TelegramClient, functions, types, utils, errors, sync
from telethon.tl.types import (
    InputPeerEmpty, InputPeerChannel, ChannelParticipantsAdmins,
    UserStatusRecently, UserStatusLastMonth, UserStatusLastWeek, UserStatusOffline,
    UserStatusOnline, InputPeerUser, PeerUser, ChannelParticipantsSearch
)
from telethon.tl.functions.messages import GetDialogsRequest, ReportSpamRequest
from telethon.tl.functions.channels import (
    GetFullChannelRequest, GetParticipantsRequest, JoinChannelRequest, InviteToChannelRequest,
    LeaveChannelRequest
)
from telethon.errors import SessionPasswordNeededError
from telethon.errors.rpcerrorlist import (
    PhoneNumberBannedError, PeerFloodError, UserPrivacyRestrictedError, ChatWriteForbiddenError,
    UserAlreadyParticipantError, FloodWaitError, ChatAdminRequiredError,
    UserChannelsTooMuchError, UserNotMutualContactError, UserBannedInChannelError
)

# Colorama ishga tushirish
init(autoreset=True)

# Telegram API ma'lumotlari
API_ID = 12456732
HashID = '7f2aa3c138aa5dd3d84330b8fa98ba84'

# Ban qilingan raqamlar ro‘yxati
TmarketNew = []

# Bir vaqtning o‘zida 5 ta ulanishni cheklash uchun semaphore
semaphore = asyncio.Semaphore(5)

async def check_phone(phone, index, total):
    """Berilgan telefon raqamini tekshirib, ban qilingan bo‘lsa ro‘yxatga qo‘shadi."""
    async with semaphore:
        print(f"{Fore.YELLOW}[{index}/{total}] Login {phone}{Style.RESET_ALL}")

        la = TelegramClient(f"sessions/{phone}", API_ID, HashID)
        await la.connect()

        if not await la.is_user_authorized():
            print(f"{Fore.RED}--> {phone} BAN QILINGAN!{Style.RESET_ALL}")
            TmarketNew.append(phone)
        else:
            print(f"{Fore.GREEN}--> {phone} Ishlamoqda!{Style.RESET_ALL}")

        await la.disconnect()

async def main():
    """Barcha raqamlarni tekshirishni boshqaruvchi funksiya."""
    with open('phone.csv', 'r') as f:
        str_list = [row[0] for row in csv.reader(f)]

    total = len(str_list)
    tasks = [check_phone(utils.parse_phone(phone), i+1, total) for i, phone in enumerate(str_list)]
    await asyncio.gather(*tasks)

    print("\n" + Fore.CYAN + "="*40)
    print(Fore.CYAN + "✅ Ban qilingan raqamlar ro‘yxati:")
    print(*TmarketNew, sep='\n')
    print("="*40 + Style.RESET_ALL)

    with open('BanNomerlar.csv', 'w', encoding='UTF-8') as writeFile:
        writer = csv.writer(writeFile, delimiter=",", lineterminator="\n")
        writer.writerows([[num] for num in TmarketNew])

def autoremove():
    """Ban qilingan raqamlarni asosiy ro‘yxatdan o‘chiradi."""
    with open("phone.csv", "r") as infile:
        collection = [line.strip() for line in infile]

    with open("BanNomerlar.csv", "r") as infile:
        banned_numbers = {line.strip() for line in infile}

    new_numbers = [num for num in collection if num not in banned_numbers]

    with open('phone.csv', 'w', encoding='UTF-8') as writeFile:
        writer = csv.writer(writeFile, lineterminator="\n")
        writer.writerows([[num] for num in new_numbers])

    print(Fore.GREEN + "✅ Ban qilingan raqamlar ro‘yxatdan o‘chirildi!\n")

def dellst():
    """Phone.csv faylidan vergullarni tozalaydi."""
    with open("phone.csv", "r") as infile, open("unban.csv", "w") as outfile:
        for line in infile:
            outfile.write(line.replace(",", ""))

    os.replace("unban.csv", "phone.csv")

if __name__ == "__main__":
    start_time = datetime.datetime.now()

    asyncio.run(main())
    autoremove()
    dellst()

    end_time = datetime.datetime.now()
    duration = (end_time - start_time).total_seconds()

    print(Fore.BLUE + f"\n⏳ Jarayon tugadi! Umumiy vaqt: {duration:.2f} soniya.")
