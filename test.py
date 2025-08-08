lista = [10, 20]  

while True:
    print('O que você vai adicionar na lista?')
    print('1 - int')
    print('2 - str')
    print('3 - remover')
    print('     ')

    escolha = input('Qual opção?:\n').strip()

    if escolha == '':
        print('Você não digitou nada\n')
        continue

    if escolha == '1':
        try:
            n1 = int(input('Digite o valor: '))
            lista.append(n1)
        except ValueError:
            print('Você não digitou um número válido.\n')
            continue

    elif escolha == '2':
        l1 = input('Digite a palavra: ')
        lista.append(l1)

    elif escolha == '3':
        print("\nLista atual com índices:")
        for i, valor in enumerate(lista):
            print(f"{i} - {valor}")

        try:
            idx = int(input('Digite o índice que deseja remover: '))
            if 0 <= idx < len(lista):
                removido = lista.pop(idx)
                print(f'Item "{removido}" removido com sucesso!')
            else:
                print('Índice inválido.')
        except ValueError:
            print('Digite um número válido para o índice.')

    else:
        print('Opção inválida. Digite 1, 2 ou 3.\n')
        continue

    print('Lista atual:', lista)

    sair = input('Quer sair? (s/n):\n').strip().lower()

    if sair == '':
        print('Você não digitou nada\n')
        continue
    elif sair == 's':
        break
    print('Acabou')

