def converter_preco(texto):
    try:
        conversao = float(texto)
        return conversao
    except ValueError:
        return None
    
produtos = [
    {"nome": "Teclado", "preco": "150.50"},
    {"nome": "Mouse", "preco": "gratis"},
    {"nome": "Monitor"}, # faltando a chave "preco"
    {"nome": "Cabo HDMI", "preco": "35.00"},
]

for produto in produtos:
    try:
        preco_prod = converter_preco(produto['preco'])
        if preco_prod is not None:
            print(f'Preço de {produto['nome']}: R${preco_prod:.2f}')
        else:
            print(f'Preço de {produto['nome']}: Inválido')
    except KeyError:
        print(f'{produto['nome']}: Ausência de chave')