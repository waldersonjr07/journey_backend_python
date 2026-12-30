def movimento(pontos, referencia):
    novos_pontos = []
    for p in pontos:
        novo_x = round(p[0] - referencia[0], 2)
        novo_y = round(p[1] - referencia [1], 2)
        novos_pontos.append((novo_x, novo_y))
    return novos_pontos

pontos = [(0.5, 0.8), (0.6, 0.7), (0.5, 0.4), (0.4, 0.6)]

resultado = movimento(pontos, pontos[0])
print(resultado)