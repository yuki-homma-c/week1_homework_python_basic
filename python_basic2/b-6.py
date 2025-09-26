import random


def dice():
    n = int(input("サイコロの面の数は?:"))
    m = int(input("何回振りますか?:"))

    if n <= 0 or m <= 0:
        return "N と M は正の整数を入力してください。"

    dice_result = []
    for _ in range(m):
        dice_result.append(random.randint(1, n))

    return dice_result


print(dice())

"""
サイコロの面の数は?:8
何回振りますか?:20
[7, 2, 5, 3, 5, 4, 3, 6, 1, 3, 8, 5, 2, 5, 2, 2, 7, 6, 3, 7]
"""
