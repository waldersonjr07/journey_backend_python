matriz = []
soma_diagonal = 0

for l in range(3):
    linha = []
    for c in range(3):
        val = int(input('Insira um valor: '))
        linha.append(val)
        if c == l:
            soma_diagonal += val
    matriz.append(linha)

print('-- MATRIZ --')
for l in range(3):
    for c in range(3):
        print(f'[{matriz[l][c]:^5}]', end='')
    print()

print(f'Soma da diagonal principal: {soma_diagonal}')