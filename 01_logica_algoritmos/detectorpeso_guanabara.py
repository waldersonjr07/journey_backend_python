# --- ÁREA DE PROCEDIMENTOS ---
def topo(maior_peso):
    print("-" * 35)
    print(" D E T E C T O R   D E   P E S A D O ")
    print(f" Maior Peso até agora: {maior_peso} Kg")
    print("-" * 35)

# --- PROGRAMA PRINCIPAL ---
maior = 0
pesado = ""

topo(maior)  # Primeira chamada

for i in range(0, 4):
    nome = input("Digite o nome: ")
    peso = float(input(f"Digite o peso de {nome} (Kg): "))
    
    if peso > maior:
        maior = peso
        pesado = nome
        
    topo(maior)  # Chamando de novo para atualizar o cabeçalho

print(f"A pessoa mais pesada foi {pesado}, com {maior} quilos.")