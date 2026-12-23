valor_casa = float(input('Qual valor do imóvel? '))
salario = float(input('Quanto você recebe? '))
anos = int(input('em quantos anos voce vai pagar? '))
parcelas = valor_casa/(anos*12)

if parcelas > salario * 0.3:
    print('Empréstimo negado.')
    print(f'Valor da parcela: R${parcelas:.2f} ao mês\nMaior que 30% de seu salário.')
else:
    print('Empréstimo aprovado.')
    print(f'valor da parcela: R${parcelas:.2f} ao mês')