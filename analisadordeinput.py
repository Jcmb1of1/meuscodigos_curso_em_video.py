algo = input('Digite alguma coisa:\n')
print(f'Digitado: {algo}', '\nTipo: ', type(algo), '\nNúmerico: ', algo.isnumeric(), '\nString: ', algo.isalpha(), '\nAlphanumerico: ', algo.isalnum(), '\nMaiúsculo: ', algo.isupper(), '\nMinúsculo', algo.islower(), '\nCapitalizado: ', algo.istitle())
#Type serve para dizer o tipo primitivo
#isnumeric pra dizer se é numero
#isalpha para dizer se é alfabético
#istitle para dizer se a primeira letra é maiúscula
#isupper/lower para dizer se é maiúsculo ou minúsculo
#alnum para dizer se é alfanumerico
