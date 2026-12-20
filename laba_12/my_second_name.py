import time

input_second_name = input("Введите вашу фамилию: ")
vowels = "аеёиоуыэюя"
count = 0

print("\nЗапуск секретного алгоритма СГЭУ...")
time.sleep(1)

print("Анализ фамилии...")
time.sleep(1)

for i in input_second_name.lower():
    if i in vowels:
        count += 1

variant = (count * 15) % 17

print("Выполняем сверхсложные вычисления...")

for percent in range(0, 101, 10):
    print(f"\rЗагрузка: {percent}%", end="", flush=True)
    time.sleep(0.2)

print("\n\nКоличество гласных:", count)
print("Номер варианта:", variant)

time.sleep(1)

print("\nПроверка интеллектуальных способностей...")
time.sleep(1)

print("Уровень интеллекта: 200 IQ")
print("Рекомендуемая оценка: 5")
print("Алгоритм не ошибается :)")
