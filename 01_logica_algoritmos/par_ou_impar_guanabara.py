def par_ou_impar(valor):
    if valor % 2 == 0:
        return "PAR"
    else:
        return "ÍMPAR"

num = int(input("Digite um número: "))
situacao = par_ou_impar(num)  # A variável 'situacao' recebe o texto devolvido
print(f"O número {num} é {situacao}!")