import sys

sys.set_int_max_str_digits(250000)


def progression():
    a = 0
    b = 1
    while True:
        yield a
        a, b = b, a + b


count = 1
for number in progression():
    if count in (5, 200, 1000, 100000):
        print(f"число {count}: {number}")
    if count == 100000:
        break
    count += 1
