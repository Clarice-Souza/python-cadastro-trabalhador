from datetime import date

def cadastrar_trabalhador():
    trabalhador = {}
    ano_atual = date.today().year

    trabalhador['nome'] = input('Nome: ')
    nascimento = int(input('Ano de nascimento: '))
    trabalhador['idade'] = ano_atual - nascimento

    trabalhador['ctps'] = int(input('CTPS (0 se não tiver): '))

    if trabalhador['ctps'] != 0:
        ano_contratacao = int(input('Ano de contratação: '))
        salario = float(input('Salário: R$ '))

        trabalhador['ano_contratacao'] = ano_contratacao
        trabalhador['salario'] = salario
        trabalhador['aposentadoria'] = trabalhador['idade'] + (35 - (ano_atual - ano_contratacao))

    return trabalhador


def mostrar_dados(trabalhador):
    print('\n--- Dados do Trabalhador ---')
    for chave, valor in trabalhador.items():
        print(f'{chave.capitalize()}: {valor}')


trabalhador = cadastrar_trabalhador()
mostrar_dados(trabalhador)
