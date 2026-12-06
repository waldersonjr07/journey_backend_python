matriz = []
soma_pares_matriz = 0
soma_terceira_coluna = 0
maior_valor_segunda_linha = 0

for l in range(3):
    linha = []
    for c in range(3):
        v = int(input(f'Insira o valor [{l}][{c}]: '))
        if v % 2 == 0:
            soma_pares_matriz += v
        if c == 2:
            soma_terceira_coluna += v
        if l == 1:
            if v > maior_valor_segunda_linha:
                maior_valor_segunda_linha = v
        linha.append(v)
    matriz.append(linha)

print('-- R E S U L T A D O --')
print('-- MATRIZ INSERIDA --\n')
for l in range(3):
    for c in range(3):
        print(f'[{matriz[l][c]:^5}]', end='')
    print()

print('\n-- SOMA DOS PARES --')
print(f'R = [{soma_pares_matriz}]')
print('\n-- SOMA DA TERCEIRA COLUNA --')
print(f'R = [{soma_terceira_coluna}]')
print('\n-- MAIOR VALOR DA 2ª LINHA --')
print(f'R = [{maior_valor_segunda_linha}]')