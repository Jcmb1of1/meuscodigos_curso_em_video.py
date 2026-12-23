nota1 = float(input('students first grade: '))
grade2 = float(input('Students second grade: '))
mean = (nota1 + grade2)/2
if mean < 5:
    print(f'Students mean: {mean}\n\033[31mFAILED')
elif 5 <= mean < 7:
    print(f'Students mean: {mean}\n\033[33mYou ll take make up exams.')
else:
    print(f'Students mean: {mean}\n\033[32mAPPROVED')