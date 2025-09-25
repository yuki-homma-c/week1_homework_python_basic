class Customer:
    def __init__(self, first_name="None", family_name="None", age=0):
        self.first_name = first_name
        self.family_name = family_name
        self.age = age

    def full_name(self):
        return f"{self.first_name} {self.family_name}"

    def entry_fee(self):
        if self.age <= 3:
            price = 0
        elif self.age < 20:
            price = 1000
        elif self.age >= 65:
            if self.age >= 75:
                price = 500
            else:
                price = 1200
        else:
            price = 1500

        return price

    def info_csv(self, seq_number=1):
        if seq_number not in range(1, 4):
            return "入力値が範囲外です"

        export_mode = {
            1: ",",
            2: "\t",
            3: "|",
        }

        seq = export_mode[seq_number]

        return f"{self.full_name()}{seq}{self.age}{seq}{self.entry_fee()}"


ken = Customer(first_name="Ken", family_name="Tanaka", age=15)
tom = Customer(first_name="Tom", family_name="Ford", age=57)
ieyasu = Customer(first_name="Ieyasu", family_name="Tokugawa", age=75)
michelle = Customer(first_name="Michelle", family_name="Tanner", age=3)


# 以降で各問のコードを追加していく
PARTITION = f"{"-"*10}"

# C-1. フルネームを取得できる
print(ken.full_name())  # "Ken Tanaka" という値を出力
print(tom.full_name())  # "Tom Ford" という値を出力
print(ieyasu.full_name())  # "Ieyasu Tokugawa" という値を出力
print(PARTITION)

# C-2. 年齢という概念の追加
print(ken.age)  # 15 という値を出力
print(tom.age)  # 57 という値を出力
print(ieyasu.age)  # 75 という値を出力
print(PARTITION)

# C-3. 年齢に応じた適切な入場料(entry_fee)を計算できる
print(ken.entry_fee())  # 1000 という値を出力
print(tom.entry_fee())  # 1500 という値を出力
print(ieyasu.entry_fee())  # 1200 という値を出力
print(PARTITION)

# C-4. 単一の顧客情報をCSV形式で取得できる
print(ken.info_csv())  # "Ken Tanaka,15,1000" という値を出力
print(tom.info_csv())  # "Tom Ford,57,1500" という値を出力
print(ieyasu.info_csv())  # "Ieyasu Tokugawa,75,1200" という値を出力
print(PARTITION)

# C-5. 3歳以下の入場料金の無料化
print(michelle.entry_fee())  # 0 という値を出力
print(PARTITION)

# C-6. 75歳以上の料金区分の追加
tester = Customer(age=75)
print(tester.entry_fee())
print(PARTITION)

# C-7. 単一顧客の情報取得形式の追加その1
print("タブ区切り")
print(ken.info_csv(2))
print(tom.info_csv(2))
print(ieyasu.info_csv(2))
print(tester.info_csv(2))
print(PARTITION)

# C-8. 単一顧客の情報取得形式の追加その2
print("パイプ区切り")
print(ken.info_csv(3))
print(tom.info_csv(3))
print(ieyasu.info_csv(3))
print(tester.info_csv(3))
