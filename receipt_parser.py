import re

with open("raw.txt", "r", encoding="utf-8") as f:
    text = f.read()

# -------- товары и их суммы --------
items = re.findall(r"\d+\.\s*\n(.+?)\n.*?\n([\d\s]+,\d{2})\nСтоимость", text)

products = []
total = 0

for name, price in items:
    price_clean = float(price.replace(" ", "").replace(",", "."))
    total += price_clean
    products.append((name.strip(), price_clean))

# -------- дата и время --------
date_match = re.search(r"Время:\s*(\d{2}\.\d{2}\.\d{4}\s\d{2}:\d{2}:\d{2})", text)
date_time = date_match.group(1) if date_match else "Не найдено"

# -------- способ оплаты --------
payment_match = re.search(r"Банковская карта|Наличные", text)
payment = payment_match.group(0) if payment_match else "Не найдено"

# -------- итог из чека --------
total_match = re.search(r"ИТОГО:\s*\n([\d\s]+,\d{2})", text)
receipt_total = 0

if total_match:
    receipt_total = float(total_match.group(1).replace(" ", "").replace(",", "."))

# -------- вывод --------
print("Дата и время:", date_time)
print("Способ оплаты:", payment)
print("\nТовары:")

for name, price in products:
    print("-", name, "=", price)

print("\nСумма посчитанная:", total)
print("Сумма в чеке:", receipt_total)