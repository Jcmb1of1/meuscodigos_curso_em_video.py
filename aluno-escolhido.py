import random
a1 = input('Qual o nome do primeiro aluno?\n')
a2 = input('Qual o nome do segundo aluno?\n')
a3 = input('Qual o nome do terceiro aluno?\n')
a4 = input('Qual o nome do quarto aluno?\n')
alunos = [a1, a2, a3, a4]
print(f'O aluno escolhido foi: {random.choice([a1, a2, a3, a4])}')
random.shuffle(alunos)
print(f'e a ordem que eles vão se apresentar: {alunos}')