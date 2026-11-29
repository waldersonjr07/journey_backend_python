def exibir_resumo_servico(cliente, servico, valor):
    print('-' * 35)
    print('N O T A  D E  S E R V I Ç O')
    print('NOME     ---     SERVIÇO     ---     VALOR')
    print(f'{cliente} -- {servico} -- R${valor:.2f}')
    print('-' * 35)

nome_cliente = input('Nome do cliente: ')
nome_servico = input('Serviço feito: ')
valor_servico = float(input('Valor do serviço: '))
print('\n')

exibir_resumo_servico(nome_cliente, nome_servico, valor_servico)

exibir_resumo_servico('João', 'Sistema Web', 2000)