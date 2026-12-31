import random

salary = int(input("Какая у вас зарплата: "))
bonus = bool(random.randint(0, 1))
print(bonus)

if bonus is True:
    salary += random.randint(1, 1000)

print(salary)
