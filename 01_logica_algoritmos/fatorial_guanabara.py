def fatorial(n):
    fat = 1
    for i in range(1, n + 1):
        fat *= i
    return fat

numero = int(input("Quer o fatorial de qual número? "))
resultado = fatorial(numero)
print(f"O fatorial de {numero}! é {resultado}")