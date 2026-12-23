from datetime import date
ano = int(input('Enter your birth year:\n'))
age = date.today().year - ano
if age <= 9:
    print(f'Age: {age}\nCategory: Kids')
elif age <= 14:
    print(f'Age: {age}\nCategory: Youth')
elif age <= 19:
    print(f'Age: {age}\nCategory: Junior')
elif age <= 25:
    print(f'Age: {age}\nCategory: Senior')
else:
    print(f'Category: Master')
