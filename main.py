import os
import shutil
from colorama import init, Fore, Style

init(autoreset=True)  # Ranglar avtomatik tiklanadi


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def center_text(text, width):
    return text.center(width)


def print_menu():
    clear()
    terminal_width = shutil.get_terminal_size().columns

    lines = [
        "╔════════════════════════════════════════╗",
        "║  🚀  AVTO GURUH 🚀 @TermuxCoderUz     ║",
        "╠════════════════════════════════════════╣",
        "║ 1️⃣  📱 Raqam ulash                     ║",
        "║ 2️⃣  ✅ Raqamlarni tekshirish           ║",
        "║ 3️⃣  🧹 phone.csv bosh qatorni tozalash ║",
        "║ 4️⃣  🚫 Ban qilinganlarni filterlash    ║",
        "║ 5️⃣  📢 Yangi guruh ochish              ║",
        "║ 6️⃣  🚪 Guruh/kanaldan chiqish          ║",
        "║ 0️⃣  🔴 Chiqish                         ║",
        "╚════════════════════════════════════════╝"
    ]

    for line in lines:
        print(center_text(Fore.CYAN + line, terminal_width))


def run_script(script_name):
    print(Fore.YELLOW + f"\n🔄 {script_name} fayli ishga tushyapti...\n")
    os.system(f"python {script_name}")


def asosiy_menu():
    while True:
        print_menu()
        try:
            tanlov = input(Fore.GREEN + Style.BRIGHT + "\n👉 Tanlovni kiriting: ")

            if tanlov == "1":
                run_script("1.py")
            elif tanlov == "2":
                run_script("2.py")
            elif tanlov == "3":
                run_script("3.py")
            elif tanlov == "4":
                run_script("4.py")
            elif tanlov == "5":
                run_script("5.py")
            elif tanlov == "6":
                run_script("6.py")
            elif tanlov == "7":
                run_script("post.py")
            elif tanlov == "0":
                print(Fore.GREEN + "\n✅ Dasturdan chiqildi. Xayr!")
                break
            else:
                print(Fore.RED + "\n❌ Noto‘g‘ri tanlov! Qaytadan urinib ko‘ring.")

        except KeyboardInterrupt:
            print(Fore.RED + "\n⛔ To‘xtatildi!")
            break

        input(Fore.BLUE + "\n⏎ Davom etish uchun Enter tugmasini bosing...")


if __name__ == "__main__":
    asosiy_menu()
