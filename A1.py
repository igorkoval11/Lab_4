import time
import random

n = int(input('Сколько примеров: '))
correct = 0
times = []

for i in range(n):
    a = random.randint(2, 9)
    b = random.randint(2, 9)
    
    while True:
        start = time.time()
        try:
            answer = int(input(f'{a} * {b} = '))
            t = time.time() - start
            times.append(t)
            
            if answer == a * b:
                print(f'Верно ({t:.1f} сек)')
                correct += 1
            else:
                print(f'Неверно. Ответ: {a*b} ({t:.1f} сек)')
            break
        except:
            print('Введите число')
        print()

total_time = sum(times)
avg_time = total_time / len(times)
percent = correct / n * 100

print('-' * 20)
print(f'Общее время: {total_time:.1f} сек')
print(f'Среднее время: {avg_time:.1f} сек')
print(f'Правильных ответов: {correct}/{n}')
print(f'Процент: {percent:.1f}%')