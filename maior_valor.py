a = int(input('Type a number:\n'))
b = int(input('Type another number:\n'))
if a > b:
    print(f'first number ({a}) is greater than the second number ({b})')
elif b > a:
    print(f'Second number ({b}) is greater than the first number ({a})')
else:
    print('Both numbers have the same value.')