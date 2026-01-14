import os

def clean_phone_csv():
    """Phone.csv dagi bo‘sh qatorlarni, vergullarni va '+' belgisini olib tashlaydi."""
    cleaned_lines = []

    with open("phone.csv", "r", encoding="utf-8") as infile:
        for line in infile:
            line = line.strip()  # Bo‘sh joylarni olib tashlash
            if line:  # Bo‘sh qatordan qochish
                cleaned_line = line.replace(",", "").lstrip("+")  # Vergul va '+' olib tashlash
                cleaned_lines.append(cleaned_line)

    with open("phone.csv", "w", encoding="utf-8") as outfile:
        outfile.writelines("\n".join(cleaned_lines) + "\n")  # Formatni saqlash

    print("✅ Bo‘sh qatorlar, vergullar va '+' belgisi olib tashlandi!")

if __name__ == "__main__":
    clean_phone_csv()
