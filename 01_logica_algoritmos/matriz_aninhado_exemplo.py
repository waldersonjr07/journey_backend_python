matriz = []

# Preenchendo uma matriz 3x3
for l in range(3):          # Para cada linha (0, 1, 2)
    linha = []              # Cria uma linha vazia nova
    for c in range(3):      # Para cada coluna (0, 1, 2)
        val = int(input(f"Digite o valor para [{l}, {c}]: "))
        linha.append(val)
    matriz.append(linha)    # Joga a linha pronta dentro da matriz

# Exibindo formatado igual tabela (como o Guanabara faz na aula)
print("\n--- MATRIZ FORMATADA ---")
for l in range(3):
    for c in range(3):
        print(f"[{matriz[l][c]:^5}]", end="")  # :^5 centraliza em 5 espaços; end="" não pula linha
    print()  # Pula para a próxima linha quando acaba as colunas