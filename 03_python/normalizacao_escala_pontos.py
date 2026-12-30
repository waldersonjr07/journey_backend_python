def normalizando_escala(pontos_relativos, escala):
    if escala == 0:
        return []
    novos_p_relativos = []
    for ponto in pontos_relativos:
        div_x = ponto[0]/escala
        div_y = ponto[1]/escala
        novos_p_relativos.append((div_x, div_y))
    return novos_p_relativos

pontos_relativos = [(0.0, 0.0), (0.1, -0.2), (0.0, -0.4)]
escala = 0.4

resultado = normalizando_escala(pontos_relativos, escala)
print(resultado)