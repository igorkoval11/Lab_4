while True:
    s = input('Введите 0 и 1: ')
    
    if len(s) < 5:
        print('Минимум 5 символов')
        continue
        
    if not all(c in '01' for c in s):
        print('Только 0 и 1')
        continue
        
    break

total = len(s)
lost = s.count('0')

current = 0
max_zero = 0
for c in s:
    if c == '0':
        current += 1
        if current > max_zero:
            max_zero = current
    else:
        current = 0

percent = lost / total * 100

if percent <= 1:
    quality = 'Отличное'
elif percent <= 5:
    quality = 'Хорошее'
elif percent <= 10:
    quality = 'Удовлетворительное'
elif percent <= 20:
    quality = 'Плохое'
else:
    quality = 'Критическое'

print(f'Всего пакетов: {total}')
print(f'Потеряно: {lost}')
print(f'Макс последовательность потерь: {max_zero}')
print(f'Процент потерь: {percent:.1f}%')
print(f'Качество: {quality}')