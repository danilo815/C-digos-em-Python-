while True:
    cpf = input('Digite o CPF: ').replace('.', '').replace('-', '').strip()

    # Verifica se tem 11 dígitos
    if len(cpf) != 11 or not cpf.isdigit():
        print('CPF inválido! Deve ter 11 números.')
        continue

    # Verifica se todos os dígitos são iguais (ex.: 11111111111, 22222222222)
    if cpf == cpf[0] * 11:
        print('CPF inválido! Todos os dígitos são iguais.')
        continue

    # Pega apenas os primeiros 9 dígitos
    nove_digitos = cpf[:9]

    # Cálculo do primeiro dígito verificador
    soma = 0
    for i, multiplicador in enumerate(range(10, 1, -1)):
        soma += int(cpf[i]) * multiplicador

    digito1 = (soma * 10) % 11
    if digito1 == 10:
        digito1 = 0

    print(f'O primeiro dígito é {digito1}')

    escolha = input('Deseja consultar outro CPF (s/n): ').upper().strip()

    if escolha == '':
        print('Você não digitou nada')
        continue
    elif escolha not in ('S', 'N'):
        print('Por favor digite apenas (s/n)')
        continue
    if escolha == 'N':
        break
        
print('Acabou')

