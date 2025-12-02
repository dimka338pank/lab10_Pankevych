import matplotlib.pyplot as plt

try:
    with open("sharlotka.txt", "r", encoding='utf-8') as f2:
        text_from_f2 = f2.read()
        text = text_from_f2.lower()

        vowels = ["a", "e", "i", "o", "u"]
        vowel_counts = {}
        for vowel in vowels:
            count = text.count(vowel)
            vowel_counts[vowel] = count

    vowel_keys = list(vowel_counts.keys())
    vowel_values = list(vowel_counts.values())

    plt.figure(figsize=(8, 6))
    plt.bar(vowel_keys, vowel_values, color='orange', edgecolor='black')
    plt.grid(axis = 'y')
    plt.title("Гістограма частоти голосних літер", fontsize=12)
    plt.xlabel("Голосні літери")
    plt.ylabel("Кількість")

    plt.savefig("task3.png")
    
    plt.show()
except FileNotFoundError:
    print(f"Файл sharlotka.txt не знайдено")