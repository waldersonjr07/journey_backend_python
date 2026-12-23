pedidos = [
    {"item": "Filtro de óleo", "total": "120.00", "qtd": 3},
    {"item": "Vela de ignição", "total": "90.00", "qtd": 0},
    {"item": "Correia dentada", "total": "abc", "qtd": 2},
    {"item": "Óleo 5W30", "total": "250.00"},  # faltando a chave "qtd"
    {"item": "Pastilha", "total": "180.00", "qtd": 2},
]

for pedido in pedidos:
    try:
        total_convertido = float(pedido["total"])
        preco_unitario = total_convertido / pedido["qtd"]
        print(f"Preço unitário de {pedido['item']}: R$ {preco_unitario:.2f}")
    except ZeroDivisionError:
        print(f"Erro em {pedido['item']}: quantidade não pode ser zero.")
    except ValueError:
        print(f"Erro em {pedido['item']}: valor incorreto.")
    except KeyError:
        print(f"Erro em {pedido['item']}: ausência de chave.")