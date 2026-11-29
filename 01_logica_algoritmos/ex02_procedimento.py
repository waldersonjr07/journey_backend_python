def gerar_tabuada(numero, limite):
    while limite <= 0:
        print('Erro: Insira um valor maior que 0')
        limite = int(input('Insira o limite: '))

    print(f'--- TABUADA DO {numero} AO {limite} ---')
    for i in range(1, limite + 1):
        print(f'{numero} x {i}= {numero*i}')

numero_usuario = int(input('Insira um número: '))
limite_usuario = int(input('Insira o limite: '))

gerar_tabuada(numero=numero_usuario, limite=limite_usuario)

gerar_tabuada(10, 5)

gerar_tabuada(int(input('Insira outro valor: ')), int(input('Insira outro limite: ')))