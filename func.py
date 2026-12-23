def func1grau(função):
    if len(função) == 5: #AxX+B
        a = int(função[0]) #A
        x = int(função[2]) #X
        b = int(função[4]) #B
        if função[3] == '+':
            funcfinal = a*x + b
            print(funcfinal)
        else:
            funcfinal = x*a - b
            print(funcfinal)
    else:
        print('Inválido')


recebido = str(input('Digite uma função(a*x+b/-b)\n'))
func1grau(recebido)
