import numpy as np
A = np.random.randint(1, 15, 7)
B = np.random.randint(1, 15, 7)
print(f"Масив А: {A}")
print(f"Масив B: {B}")

print(f"Додавання (A + B): {A + B}")
print(f"Віднімання (A - B): {A - B}")
print(f"Множення (A * B): {A * B}")
div = np.round(A / B, 2)
print(f"Ділення (A / B): {div}")

C = np.concatenate([A, B])
print(f"Об'єднаний масив (А+В): {C}")

print(f"Максимальний елемент: {np.max(C)}")
print(f"Мінімальний елемент: {np.min(C)}")
print(f"Сума всіх елементів: {np.sum(C)}")
print(f"Добуток усіх елементів: {np.prod(C)}")