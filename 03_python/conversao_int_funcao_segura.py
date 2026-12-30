def converte_para_int(texto):
    try:
        conversao = int(texto)
        return conversao
    except ValueError:
        return None
        
usuarios = [
    {"nome": "João", "idade": "25"},
    {"nome": "Maria", "idade": "invalido"},
    {"nome": "Pedro"}, # faltando a chave "idade"
    {"nome": "Ana", "idade": "30"},
]

for user in usuarios:
    try:
        idade = converte_para_int(user['idade'])
        if idade is not None:
            print(f'{user['nome']}: {idade} anos')
        else:
            print(f'{user['nome']}: idade inválida')
    except KeyError:
        print(f'{user['nome']}: sem chave "idade"')