print('Hello, World!')

for i in range(0, 6):
    for j in range(0, i):
        print(' '*(5-i-1),end=' ')
        print('*', end='')
    print()    