digito = (input('Digite um numero inteiro: '))
digitoint = int(digito)
milhar =  digitoint // 1000 % 10
centena =  digitoint// 100 % 10
dezena =  digitoint// 10 % 10
unidade =  digitoint// 1 % 10
print(f'Milhar: {milhar}\nCentena: {centena}\nDezena: {dezena}\nUnidade: {unidade}')
