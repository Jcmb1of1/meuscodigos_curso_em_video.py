from datetime import date

atual = date.today().year
print(f'Todays date: {date.today()}')

sexo = str(input('What is your gender?[M/F]\n').lower().strip())

if sexo in ['m', 'masc', 'masculino', 'masculine']:

    year = int(input('when were you born?\n'))
    age = atual - year

    if age < 18:
        print(f'Age: {age}\nTheres still {18-age} years left until you need to enlist in the army\nYou are going to enlist in {atual+(18-age)}.')
    elif age == 18:
        print(f'Age: {age}\nYou need to enlist in the army this year.')
    else:
        print(f'Age: {age}\nITS {age-18} YEARS PAST YOUR ENLISTMENT TIME, GO ENLIST NOW.\nShould have enlisted in {atual-(age-18)}.')

else:
    print('You dont need to enlist in the army')