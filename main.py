print('Hello, GitHub!')

for i in range(1, 10):
    for j in range(1, 10):
        print(i * j, end='\t')
    print()
    
sum_odd = 0
for num in range(1, 101):
    if num % 2 != 0:
        sum_odd += num
print("Сумма нечётных чисел от 1 до 100:", sum_odd)

n = int(input("Введите число: "))
print("Делители числа", n, ":")
for i in range(1, n + 1):
    if n % i == 0:
        print(i)
        
        
n = int(input("Введите число: "))
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print("Факториал числа", n, "равен", factorial)


n = int(input("Введите длину последовательности: "))
fib = [0, 1]
for i in range(2, n):
    fib.append(fib[i-1] + fib[i-2])
print("Последовательность Фибоначчи:", fib[:n])


import random
numbers = [random.randint(-59, 50) for _ in range(10)]
print("Список чисел:", numbers)

even_numbers = [x for x in numbers if x % 2 == 0]
print("Чётные числа:", even_numbers)

print("Максимум:", max(numbers))
print("Минимум:", min(numbers))


nums = []
for i in range(5):
    num = int(input("Введите число: "))
    nums.append(num)
nums.sort()
print("Отсортированный список:", nums)

unique_list = []
for num in numbers:
    if num not in unique_list:
        unique_list.append(num)
print("Список без дубликатов:", unique_list)

numbers[0], numbers[-1] = numbers[-1], numbers[0]
print("Список после обмена:", numbers)


import random

# 1. Генерация списка случайных чисел
numbers = [random.randint(-50, 50) for _ in range(10)]
print("1. Случайные числа:", numbers)
print()

# 2. Словарь студентов и средний балл
students = {
    "Аня": 4,
    "Андрей": 2,
    "Маша": 3,
    "Сережа": 4,
    "Анастасия": 2
}
sum_marks = sum(students.values())
average = sum_marks / len(students)
print("2. Словарь студентов:", students)
print("   Средний балл:", average)
print()

# 3. Подсчет букв в строке
text = input("3. Введите любую строку: ")
letter_count = {}
for letter in text:
    if letter != " ":  # пропускаем пробелы
        if letter in letter_count:
            letter_count[letter] += 1
        else:
            letter_count[letter] = 1
print("   Количество букв:", letter_count)
print()

# 4. Словарь квадратов чисел
squares = {}
for i in range(1, 11):
    squares[i] = i * i
print("4. Квадраты чисел:", squares)
print()

# 5. Словарь из двух списков
keys = ["яблоко", "банан", "апельсин"]
values = [50, 30, 70]
fruit_dict = {}
for i in range(len(keys)):
    fruit_dict[keys[i]] = values[i]
print("5. Словарь из списков:", fruit_dict)
print()






import random

# 1. Создать два множества и вывести их пересечение и объединение
print("1. Два множества:")
# Создаем первое множество из случайных чисел
set1 = set()
for i in range(5):
    set1.add(random.randint(1, 10))
    
# Создаем второе множество из случайных чисел  
set2 = set()
for i in range(5):
    set2.add(random.randint(1, 10))

print("   Первое множество:", set1)
print("   Второе множество:", set2)
print("   Пересечение (общие элементы):", set1 & set2)
print("   Объединение (все элементы вместе):", set1 | set2)
print()

# 2. Найти все уникальные слова в тексте
print("2. Уникальные слова:")
text = input("   Введите текст: ")
# Разбиваем текст на слова
words = text.split()
# Превращаем список в множество - дубликаты удалятся автоматически
unique_words = set(words)
print("   Уникальные слова:", unique_words)
print()

# 3. Найти общие элементы двух списков
print("3. Общие элементы списков:")
# Создаем два списка со случайными числами
list1 = [random.randint(1, 10) for _ in range(6)]
list2 = [random.randint(1, 10) for _ in range(6)]

print("   Первый список:", list1)
print("   Второй список:", list2)

# Превращаем списки в множества
set_list1 = set(list1)
set_list2 = set(list2)

# Находим общие элементы
common = set_list1 & set_list2
print("   Общие элементы:", common)
print()

# 4. Проверить, является ли одно множество подмножеством другого
print("4. Проверка подмножества:")
# Создаем два множества
set_a = {8, 9, 10}
set_b = {1, 2, 3, 4, 5}

print("   Множество A:", set_a)
print("   Множество B:", set_b)

# Проверяем, является ли A подмножеством B
if set_a.issubset(set_b):
    print("   Да, A является подмножеством B")
else:
    print("   Нет, A не является подмножеством B")
print()

# 5. Удалить из множества элементы, которые меньше заданного числа
print("5. Удаление маленьких элементов:")
# Создаем множество со случайными числами
my_set = set()
for i in range(8):
    my_set.add(random.randint(1, 20))

print("   Исходное множество:", my_set)

# Задаем число для сравнения
number = 50
print("   Удаляем элементы меньше", number)

# Создаем новое множество без маленьких элементов
new_set = set()
for element in my_set:
    if element >= number:
        new_set.add(element)

print("   Новое множество:", new_set)



import random

# 1. Уникальные значения из 20 случайных чисел
print("1. Уникальные числа:")
numbers = []
for i in range(20):
    numbers.append(random.randint(1, 10))
    
print("   Все числа:", numbers)

unique_numbers = list(set(numbers))
print("   Уникальные числа:", unique_numbers)
print()

# 2. Словарь повторений чисел
print("2. Сколько раз встречается каждое число:")
numbers_list = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5, 5]
print("   Список чисел:", numbers_list)

count_dict = {}
for num in numbers_list:
    if num in count_dict:
        count_dict[num] += 1
    else:
        count_dict[num] = 1

print("   Количество повторений:", count_dict)
print()

# 3. Множество длинных слов
print("3. Длинные слова:")
words = ["стройка", "фермер", "фига", "дом", "пайтон", "циркуль"]
print("   Все слова:", words)

long_words = set()
for word in words:
    if len(word) > 5:
        long_words.add(word)

print("   Слова длиннее 5 букв:", long_words)
print()

# 4. Количество слов в предложении
print("4. Считаем слова в предложении:")
sentence = input("   Введите предложение: ")

words = sentence.split()
word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print("   Сколько раз каждое слово встречается:", word_count)
print()

# 5. Удаление дубликатов через множество
print("5. Убираем повторяющиеся числа:")
numbers_with_duplicates = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
print("   Список с повторениями:", numbers_with_duplicates)

# Превращаем в множество (убираем дубликаты)
temp_set = set(numbers_with_duplicates)
# Возвращаем обратно в список
unique_list = list(temp_set)

print("   Список без повторений:", unique_list)
print()

# 6. Самый дорогой товар
print("6. Самый дорогой товар:")
products = {
    "хлеб": 50,
    "молоко": 80,
    "сыр": 300,
    "колбаса": 250,
    "шоколад": 120
}
print("   Все товары и цены:", products)

max_price = 0
most_expensive = ""

for product, price in products.items():
    if price > max_price:
        max_price = price
        most_expensive = product

print("   Самый дорогой товар:", most_expensive)
print("   Его цена:", max_price)
print()

# 7. Частые имена
print("7. Анализ имён:")
names = ["Аня", "Ваня", "Маша", "Аня", "Петя", "Маша", "Маша", "Ваня"]
print("   Список имён:", names)

name_count = {}
for name in names:
    if name in name_count:
        name_count[name] += 1
    else:
        name_count[name] = 1

print("   Сколько раз каждое имя:", name_count)

repeated_names = []
for name, count in name_count.items():
    if count > 1:
        repeated_names.append(name)

print("   Имена, которые повторяются:", repeated_names)

# Находим самое частое имя
max_count = 0
most_common = ""
for name, count in name_count.items():
    if count > max_count:
        max_count = count
        most_common = name

print("   Самое частое имя:", most_common)
print("   Оно встречается", max_count, "раз")
print()

# 8. Позиции символов в строке
print("8. Первые позиции символов:")
text = input("   Введите строку: ")

char_positions = {}
for i in range(len(text)):
    char = text[i]
    if char not in char_positions:
        char_positions[char] = i

print("   Символ и его первая позиция:", char_positions)
