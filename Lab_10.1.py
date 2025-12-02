B = [15, -2, -3, -19, -2, -7, -14, 11, -19, 0, 4, -10, 18, -3, 6, -16]
positive_indices = []
for i in range(len(B)):
    if B[i] > 0:
        positive_indices.append(i)
if len(positive_indices) < 2:
    print("У списку менше двох додатних чисел.")
else:
    start_index = positive_indices[0]
    end_index = positive_indices[1]
product = 1
for j in range(start_index + 1, end_index):
    product *= B[j]

print(f"Список B: {B}")
print(f"Перший додатний (індекс {start_index}): {B[start_index]}")
print(f"Другий додатний (індекс {end_index}): {B[end_index]}")
print(f"Елементи між ними: {B[start_index + 1:end_index]}")
print(f"Добуток: {product}")