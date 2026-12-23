user = int(input('Digite:\n[1]Binário\n[2]Octal\n[3]Hexadecimal\n'))
num = 0
if user == 1:
    num = int(input('Que número você quer transformar em binário?\n'))
    print(f'{num} em binário: {bin(num)[2:]}')
elif user == 2:
    num = int(input('Que número você quer transformar em octal?\n'))
    print(f'{num} em octal: {oct(num)[2:]}')
elif user == 3:
    num = int(input('Que número você quer transformar em hexadecimal?\n'))
    print(f'{num} em hexadecimal: {hex(num)[2:]}')
else:
    print('Digite algo válido.')