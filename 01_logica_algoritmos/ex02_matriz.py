matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

for l in range(3):
    for c in range(3):
        print(f'[{matriz[l][c]:^5}]', end='')
    print()

lin = int(input('Escolha a linha (0 a 2): '))
col = int(input('Escolha a coluna (0 a 2): '))
matriz[lin][col] = 'x'

for l in range(3):
    for c in range(3):
        print(f'[{matriz[l][c]:^5}]', end='')
    print()