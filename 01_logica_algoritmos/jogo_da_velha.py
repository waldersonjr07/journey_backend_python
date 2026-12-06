def exibir_tabuleiro(tab):
    print()
    for l in range(3):
        for c in range(3):
            print(f'[{tab[l][c]:^5}]', end='')
        print()
    print()

def fazer_jogada(matriz, jogador):
    while True:
        escolha = input(f'Jogador [{jogador}] escolha uma posição: ').strip()
        if escolha != 'X' and escolha != 'O':
            for l in range(3):
                for c in range(3):
                    if matriz[l][c] == escolha:
                        matriz[l][c] = jogador
                        return
        print('Posição inválida, tente novamente')

def verificar_vitoria(matriz, jogador):
    for l in range(3):
        if matriz[l][0] == jogador and matriz[l][1] == jogador and matriz[l][2] == jogador:
            return True
    for c in range(3):
        if matriz[0][c] == jogador and matriz[1][c] == jogador and matriz[2][c] == jogador:
            return True
    if matriz[0][0] == jogador and matriz[1][1] == jogador and matriz[2][2] == jogador:
        return True
    if matriz[0][2] == jogador and matriz[1][1] == jogador and matriz[2][0] == jogador:
        return True

matriz = [['1', '2', '3'], ['4', '5', '6'], ['7', '8', '9']]
jogador_atual = 'X'
rodadas = 0

while True:
    exibir_tabuleiro(tab=matriz)
    fazer_jogada(matriz, jogador_atual)
    rodadas += 1

    if verificar_vitoria(matriz, jogador_atual):
        exibir_tabuleiro(matriz)
        print(f'GAME OVER! O jogador [{jogador_atual}] venceu!!!')
        break

    if rodadas == 9:
        exibir_tabuleiro(matriz)
        print('DEU VELHA! Jogo empatado.')
        break

    if jogador_atual == 'X':
        jogador_atual = 'O'
    else:
        jogador_atual = 'X'    