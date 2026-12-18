number_value = 67

while True:
    nubmer = int(input("Угадайте цифру от 60 до 70: "))
    if nubmer == number_value:
        print("Поздравляю! Вы угадали цифру!")
        break
    else:
        print("Вы не угадали! Попробуйте еще раз!")
