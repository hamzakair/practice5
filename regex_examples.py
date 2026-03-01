import re

text = "My number is 87071234567 and 7771234567"

# search — первое совпадение
m = re.search(r"\d+", text)
print("search:", m.group())

# findall — все совпадения
nums = re.findall(r"\d+", text)
print("findall:", nums)

# split — разделение
words = re.split(r"\s+", text)
print("split:", words)

# sub — замена
hidden = re.sub(r"\d", "*", text)
print("sub:", hidden)

# match — начало строки
m2 = re.match(r"My", text)
print("match:", m2.group() if m2 else "no match")

# спец-последовательности
print("words:", re.findall(r"\w+", text))
print("digits:", re.findall(r"\d{3,}", text))

# флаг IGNORECASE
print("ignorecase:", re.findall(r"my", text, re.IGNORECASE))