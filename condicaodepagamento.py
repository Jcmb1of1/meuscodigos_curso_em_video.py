valor_do_produto = float(input('Digite o valor do produto >> '))
metodo = int(input('Qual método de pagamento?\n[1]Dinheiro/cheque\n[2]Cartão\n'))

vf = 0
if metodo == 1:
    vf = valor_do_produto - valor_do_produto * 0.1
    print(f'Aplicado desconto de 10%\n Valor final: {vf:.2f}')
elif metodo == 2:
    parcelas = int(input('Quantas parcelas >>\n'))
    if parcelas == 1:
        vf = valor_do_produto - valor_do_produto * 0.05
        print(f'Aplicado desconto de 5%\n Valor final: {vf:.2f}')
    elif parcelas == 2:
        vf = valor_do_produto
        print(f'Nenhum desconto aplicado.\nValor final: {vf:.2f}\nValor das parcelas: {vf/parcelas}')
    else:
        vf = valor_do_produto + valor_do_produto * 0.20
        print(f'Aplicado juros de 20%\nValor final: {vf:.2f}\nValor das parcelas: {vf/parcelas}')

else:
    print('Digite algo válido')
