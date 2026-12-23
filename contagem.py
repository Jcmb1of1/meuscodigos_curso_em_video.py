from time import sleep
n = int(input('Digite um numero para iniciar a contagem: '))
n2 = int(input('Digite um numero para finalizar a contagem: '))
if n2 < n:
    for i in range(n, n2-1, -1):
        print(i)
        sleep(1)
    print('BOOM!🎉')
else:
    for i in range(n, n2+1):
        print(i)
        sleep(1)
    #print(f'{n2}!!')
