print("Введіть 16 чисел у діапазоні від -10 до 10")
B = []
try:
    for i in range(0, 16):
        num = int(input(f"Введіть число №{i+1}: "))
        B.append(num)
    print(B)
except ValueError:
    print("Будь ласка, вводьте лише числові значення.")