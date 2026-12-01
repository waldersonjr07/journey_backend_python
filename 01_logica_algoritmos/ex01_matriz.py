matriz = []
maior_val = 0
soma_par = 0
soma_coluna = 0

for l in range(3):
    linha = []
    for c in range(3):
        val = int(input(f'Digite o valor para [{l}, {c}]: '))
        if val % 2 == 0:
            soma_par += val
        for matriz in [1]:
            max(val)
        for matriz in [l][2]:
            soma_coluna += val
        linha.append(val)
    matriz.append(linha)

print('\n--- Matriz ---')
for l in range(3):
    for c in range(3):
        print(f'{matriz[l][c]:^5}', end='')
    print()