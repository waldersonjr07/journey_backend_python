clientes = [
    {"nome": "Ana", "idade": "25"},
    {"nome": "Bruno", "idade": "abc"},
    {"nome": "Carlos"},
]

for cliente in clientes:
    try:
        idade_int = int(cliente['idade'])
        print(f'{cliente['nome']} tem {idade_int} anos')
    except ValueError:
        print(f'{cliente['nome']} está com a idade inválida')
    except KeyError:
        print(f'{cliente['nome']} está com ausência de chave')