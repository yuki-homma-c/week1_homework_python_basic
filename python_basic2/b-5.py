def main():
    split_numbers = input("データを入力してください(スペース区切り) >").split()
    int_numbers = []
    for i in split_numbers:
        int_numbers.append(int(i))

    total_value(int_numbers)

    max_value(int_numbers)

    min_value(int_numbers)

    average_value(int_numbers)


def total_value(numbers):
    total_value = 0
    for n in numbers:
        total_value += n

    print(f"合計値: {total_value}")


def max_value(numbers):
    max_value = numbers[0]
    for n in numbers:
        if n > max_value:
            max_value = n

    print(f"最大値: {max_value}")


def min_value(numbers):
    min_value = numbers[0]
    for n in numbers:
        if n < min_value:
            min_value = n

    print(f"最小値: {min_value}")


def average_value(numbers):
    elements = 0
    total_value = 0
    for n in numbers:
        total_value += n
        elements += 1

    print(f"平均値: {total_value // elements}")


if __name__ == "__main__":
    main()

"""
データを入力してください(スペース区切り) > 1 1 2 3 5 8 13 21
合計値: 54
最大値: 21
最小値: 1
平均値: 6
"""
