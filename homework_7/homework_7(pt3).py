def add_text(text, plus=10):
    num = int(text.split(":")[1])
    return num + plus


print(add_text("Результат операции: 42"))
print(add_text("Результат операции: 54"))
print(add_text("Результат работы программы: 209"))
print(add_text("Результат: 2"))
