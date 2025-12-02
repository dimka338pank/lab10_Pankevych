with open("text.txt", "w", encoding='utf-8') as file1:
    for i in range(1, 10):
        file1.write("a" * i + "\n")