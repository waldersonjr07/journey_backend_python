faturas = [
    {"cliente": "Planeta Motores", "valor": "1500.50"},
    {"cliente": "Cliente B", "valor": "invalido"},
    {"cliente": "Cliente C"}, # faltando a chave "valor"
    {"cliente": "Cliente D", "valor": "800.00"},
    {"cliente": "Cliente E", "valor": None},
]

total = 0.0
ignoradas = 0

for fatura in faturas:
    try:
        convertendo_valor = float(fatura["valor"])
        total += convertendo_valor
    except ValueError:
        print(f"{fatura['cliente']} possui uma string inválida")
        ignoradas += 1
    except KeyError:
        print(f"{fatura['cliente']} não possui a chave 'valor'")
        ignoradas += 1
    except TypeError:
        print(f"{fatura['cliente']} está com valor vazio (None)")
        ignoradas += 1

print(f"\nTotal válido: R$ {total:.2f}")
print(f"Faturas ignoradas: {ignoradas}")