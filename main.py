def read_file():
    with open("web_clients_correct.csv", "r", encoding="utf-8") as f:
        return f.readlines()


def process_line(line):
    parts = line.strip().split(",")
    if len(parts) < 7:
        return ""

    name, device, browser, gender, age, amount, region = parts

    if gender == "female":
        gender_text, verb = "женского", "совершила"
    else:
        gender_text, verb = "мужского", "совершил"

    if device == "mobile":
        device_text = "мобильного"
    elif device == "laptop":
        device_text = "ноутбука"
    elif device == "desktop":
        device_text = "компьютера"
    elif device == "tablet":
        device_text = "планшета"
    else:
        device_text = device

    if region == "-":
        region = "неизвестно"

    return f"Пользователь {name} {gender_text} пола, {age} лет {verb} покупку на {amount} у.е. с {device_text} браузера {browser}. Регион: {region}."


def main():
    lines = read_file()
    f = open("output.txt", "w", encoding="utf-8")

    for line in lines[1:]:
        text = process_line(line)
        if text:
            f.write(text + "\n\n")

    f.close()
    print("Данные сохранены в файл")


main()