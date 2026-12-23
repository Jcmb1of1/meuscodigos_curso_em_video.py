'''
len - conta a quantidade de caracteres
split - separa cada palavra do texto
capitalize - deixa a primeira letra do primeiro texto maiúscula
title - deixa a primeira letra de todas as palavras em minúsculo
upper - deixa o texto maiúsculo
lower - deixa o texto minusculo
replace - substitui uma palavra por outra
count - conta a quantidade de vezes que uma letra ou palavra apareceu no texto
find - acha uma palavra no texto
strip - remove os espaços inúteis
join - junta palavras
'''
#variáveis utilizadas
nome_completo = input('Nome completo:\n').strip()
nome_correto = nome_completo.title()
nome_separado = nome_correto.split()
primeiro_ultimo = [nome_separado[0], nome_separado[-1]]
nome_contrario = nome_correto[::-1]
nome_invertido = ' '.join(nome_correto.split()[::-1])
nome_maiusculo = nome_completo.upper()
nome_minusculo = nome_completo.lower()
quant_letrasp = len(nome_separado[0])
quant_letras = len(nome_completo.replace(' ', ''))
#print das variáveis
print(f'''O que você escreveu: {nome_completo}
Seu nome escrito corretamente: {nome_correto}
Seu primeiro e ultimo nome: {' '.join(primeiro_ultimo)}
Seu primeiro nome: {nome_separado[0].capitalize()}
Seu ultimo nome: {nome_separado[-1].capitalize()}
Quantidade de espaços no seu nome: {nome_correto.count(' ')}
Quantidade de caracteres: {len(nome_correto)}
Primeira letra do seu nome: {nome_correto[0]}
Ultima letra do seu nome: {nome_correto[-1].capitalize()}
Seu nome escrito invertido: {nome_invertido}
Seu nome escrito ao contrário: {nome_contrario.title()}
Seu nome em letras maiúsculas: {nome_maiusculo}
Seu nome em letras minúsculas: {nome_minusculo}
Quantidade de letras no seu primeiro nome: {quant_letrasp}
Quantidade de letras no seu nome: {quant_letras}
Quantas vezes aparece a letra A: {nome_maiusculo.count('A')}
Posição aparece a primeira vez: {nome_minusculo.find('a')}
Posicão que aparece a ultima vez: {nome_minusculo.rfind('a')}''')






