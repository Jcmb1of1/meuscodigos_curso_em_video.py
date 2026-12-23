salario = float(input('Informe o salario do funcionario: '))
if salario <= 1250:
    salario = salario + salario * 0.15
else:
    salario = salario + salario * 0.10
print(f'Novo salario do funcionario: {salario:.2f}')
