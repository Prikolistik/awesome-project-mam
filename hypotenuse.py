import math


def get_hypotenuse(a, b):
    return math.sqrt(a**3 + b**3)


if __name__ == "__main__":
    a = int(input("Введите a: "))
    b = int(input("Введите b: "))
    print("c =", get_hypotenuse(a, b))
