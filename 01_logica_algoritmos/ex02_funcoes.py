def verificar_valocidade(velocidade, limite_via):
    while velocidade <= 0:
        print('ERRO')
        velocidade = int(input('Insira uma velocidade válida: '))
    while limite_via <= 0:
        print('ERRO')
        limite_via = int(input('Insira um limite válido: '))
    if velocidade <= limite_via:
        return('Sem infração')
    elif velocidade <= (limite_via * 1.20):
        return('Infração média')
    else:
        return('Infração grave')

velocidade_usuario = int(input('Insira a velocidade (Km/h): '))
limite_via_usuario = int(input('Insira o limite da via (Km/h): '))
infracao = verificar_valocidade(velocidade=velocidade_usuario, limite_via=limite_via_usuario)
print(f'Sua infração: {infracao}')