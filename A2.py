n = int(input('Строки: '))
m = int(input('Столбцы: '))

print('\nПрямоугольник:')
for i in range(n):
    print('*' * m)

print('\nТреугольник:')
for i in range(1, n + 1):
    print('*' * i)

print('\nРамка:')
for i in range(n):
    if i == 0 or i == n - 1:
        print('*' * m)
    else:
        print('*' + ' ' * (m - 2) + '*')