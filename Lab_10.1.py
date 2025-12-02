print("Введіть цілі 10 чисел у діапазоні від -10 до 10")
B = []
for i in range(0, 10):
    try:
        num = int(input(f"Введіть число №{i+1}: "))
        B.append(num)
    except ValueError:
        print("Будь ласка, вводьте лише цілі числові значення.")
        break
print(f"Список B: {B}")
positive_indices = []
for i in range(len(B)):
    if B[i] > 0:
        positive_indices.append(i)
if len(positive_indices) < 2:
    print("У списку менше двох додатних чисел.")
else:
    start_i = positive_indices[0]
    end_i = positive_indices[1]
    product = 1
    for j in range(start_i + 1, end_i):
        product *= B[j]

    print(f"Перший додатний (індекс {start_i}): {B[start_i]}")
    print(f"Другий додатний (індекс {end_i}): {B[end_i]}")
    print(f"Елементи між ними: {B[start_i + 1:end_i]}")
    print(f"Добуток: {product}")