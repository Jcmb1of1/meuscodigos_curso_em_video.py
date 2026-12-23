c1 = c10 = c20 = c50 = 0
saque = int(input('Quanto deseja sacar?\n'))
while True:
    if saque >= 50:
        c50 = saque//50
        saque %= 50
        print(f'Cédulas de R$50: {c50}')
    if saque >= 20:
        c20 = saque//20
        saque %= 20
        print(f'Cédulas de R$20: {c20}')
    if saque >= 10:
        c10 = saque//10
        saque %= 10
        print(f'Cédulas de R$10: {c10}')
    if saque >= 1:
        c1 = saque//1
        saque %= 1
        print(f'Cédulas de R$1: {c1}')
    break
print('Obrigado, volte sempre!')