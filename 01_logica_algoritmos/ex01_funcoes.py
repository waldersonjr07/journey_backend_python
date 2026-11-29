def calcular_desconto(preco, percentual):
    desconto = preco - (preco * percentual/100)
    return desconto

preco_cliente = float(input('Insira o valor da compra: R$'))
percentual_cliente = int(input('Insira o valor do desconto sem %: '))
total_compra = calcular_desconto(preco=preco_cliente, percentual=percentual_cliente)
print(f'O valor da compra é R${preco_cliente} com desconto de {percentual_cliente}%')
print(f'O valor total da compra é R${total_compra:.2f}')