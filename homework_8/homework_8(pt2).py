import sys

sys.set_int_max_str_digits(250000)


def progression(limit=100):
    a = 0
    b = 1
    count = 0
    while count < limit:
        yield a
        a, b = b, a + b
        count += 1


count = 1
for number in progression(100000):
    if count in (5, 200, 1000, 100000):
        print(f"число {count}: {number}")
    count += 1
