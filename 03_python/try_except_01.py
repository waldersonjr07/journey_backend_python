soma_parcelas = 0

notas_brutas = [
    {"id": 101, "valor": "1500.00", "parcelas": 3},
    {"id": 102, "valor": "erro_leitura", "parcelas": 2},
    {"id": 103, "valor": "800.00", "parcelas": 0},
    {"id": 104, "valor": None, "parcelas": 1},
    {"id": 105, "valor": "450.50", "parcelas": 5},
]

for nota_bruta in notas_brutas:
    try:
        valor_convertido = float(nota_bruta['valor'])
        parcelas_validas = valor_convertido/nota_bruta['parcelas']
        soma_parcelas += valor_convertido 
        print(f'A nota {nota_bruta["id"]} tem {nota_bruta["parcelas"]} parcelas de {parcelas_validas}')
    except (ValueError, TypeError):
        print(f'Erro na leitura de valor na nota {nota_bruta["id"]}.')
    except ZeroDivisionError:
        print(f'A nota {nota_bruta["id"]} não possui parcelas.')

print(f'\nO total da soma de notas foi {soma_parcelas}!')    