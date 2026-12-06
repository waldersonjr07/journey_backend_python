matriz = []

for l in range(2):
    linha = []
    for c in range(2):
        v = int(input("Insira um valor: "))
        linha.append(v)
    matriz.append(linha)

print('-- MATRIZ --')
for l in range(2):
    for c in range(2):
        print(f'[{matriz[l][c]:^5}]', end='')
    print()

print(f'canto superior esquerdo: {matriz[0][0]}')
print(f'canto inferior direito: {matriz[1][1]}')