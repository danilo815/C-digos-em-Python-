while True:
    cpf = input('Digite o CPF: ')

    cpf = cpf.replace('.', '').replace('-', '') 

    n1 = int(cpf[0]) * 10
    n2 = int(cpf[1]) * 9
    n3 = int(cpf[2]) * 8
    n4 = int(cpf[3]) * 7
    n5 = int(cpf[4]) * 6
    n6 = int(cpf[5]) * 5
    n7 = int(cpf[6]) * 4
    n8 = int(cpf[7]) * 3
    n9 = int(cpf[8]) * 2

    res = n1 + n2 + n3 + n4  + n5 + n6 + n7 + n8 + n9

    mult_da_soma = res * 10

    div_da_mult = mult_da_soma % 11

    if div_da_mult > 9:
        print('Resultado é 0')
    elif div_da_mult < 10:
        print(f'O primeiro Digito é {div_da_mult}')

    escolha = input('Desaja cunsultar outro CPF(s/n)').upper().strip()

    if escolha == '':
        print('Você não digitou nada')
        continue

    elif escolha not in ('S', 'N'):
        print('Por favor digite apenas (s/n)')
        continue

    if escolha == 'N':
        break
    else:
        print('Por favor digite (s/n)')
        
print('Acabou')
