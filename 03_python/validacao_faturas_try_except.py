ignoradas = 0
soma = 0

faturas = [
    {"cliente": "Planeta Motores", "valor": "1500.50"},
    {"cliente": "Cliente B", "valor": "invalido"},
    {"cliente": "Cliente C"}, # faltando a chave "valor"
    {"cliente": "Cliente D", "valor": "800.00"},
    {"cliente": "Cliente E", "valor": None},
]

for fatura in faturas:
    try:
        convertendo_valor = float(fatura['valor'])
        soma += convertendo_valor
    except ValueError:
        print(f'{fatura['cliente']} possui uma string')
        ignoradas += 1
    except KeyError:
        print(f'{fatura['cliente']} não possui valor')
        ignoradas += 1
    except TypeError:
        print(f'{fatura['cliente']} está vazio')
        ignoradas += 1
        
print(f'\nTotal válido: R${soma}')
print(f'Notas inválidas: {ignoradas}')