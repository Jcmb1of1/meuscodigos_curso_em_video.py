expressao = [str(input('Digite uma expressão:\n'))]
for e in expressao:
    numaber = e.count('(')
    numfec = e.count(')')
if numaber != numfec:
    print('Expressão inválida')
else:
    print('Expressão válida')
