#lista anotações
#.append() - adiciona um item na lista na ultima posição
#.insert() - insere um item na lista na posição de escolha
#del - elimina um item de uma lista pelo índice ou pelo nome se for um dicionário
#.pop() - exclui um item de uma lista pelo índice
#.remove() - exclui um item da lista por especificação
#list - transforma em lista
#.sort() ou .sort(reverse=True) - mostra na ordem do menor pro maior/do menor pro maior
#.clear() - limpa todos os itens da lista
from sys import set_coroutine_origin_tracking_depth


#tuplas anotações
#max() - mostra o maior numero
#min() - mostra o menor numero
#sorted() - mostra os itens da tupla em ordem (alfabética ou do menor pro maior)
#.index() = mostra a posição que um elemento específico está na tupla

#fatiamento, métodos de str
#len - conta a quantidade de caracteres
#split - separa cada palavra do texto
#capitalize - deixa a primeira letra do primeiro texto maiúscula
#title - deixa a primeira letra de todas as palavras em minúsculo
#upper - deixa o texto maiúsculo
#lower - deixa o texto minusculo
#replace - substitui uma palavra por outra
#count - conta a quantidade de vezes que uma letra ou palavra apareceu no texto
#find - acha uma palavra no texto
#strip - remove os espaços inúteis
#join - junta palavras
#Type serve para dizer o tipo primitivo
#isnumeric pra dizer se é numero
#isalpha para dizer se é alfabético
#istitle para dizer se a primeira letra é maiúscula
#isupper/lower para dizer se é maiúsculo ou minúsculo
#alnum para dizer se é alfanumerico

#dicionários
#.values() - retorna os valores
#.keys() - retorna os nomes dos elementos do dicionário
#.items() - retorna os dois
#.copy() - copia os elementos do dicionário

#matplotlib
#porcentagens = np.array([sal - sum(g.values()), *g.values()]) - o asterisco desempacota uma lista
#nomes = ['Dinheiro restante', 'Transporte', 'Alimentação', 'Lazer', 'Conta de água', 'Escola/Faculdade', 'Conta de luz',
#        'Conta de internet']
#plt.pie(porcentagens, autopct=porcentador) - autopct transforma em % automaticamente, plt pie é o de pizzza
#plt.legend(labels=nomes, loc='upper left', bbox_to_anchor=(-0.4, 1.1)) - bbox mexes nos vértices x e y respectivamente
#plt.title(loc='center') - título, loc significa posição
#plt.show() - mostra o gráfic

# Herança é uma relação do tipo é UM
#Public +/ Protected # _ / Private - __

#dunder methods
#obj.__eq__(self, outro_objeto) - equal to ==
#obj.__ne__(self, outro_objeto) - not equal to !=
#obj.__lt__(self, outro_objeto) - less than <
#obj.__le__(self, outro_objeto_ - less than or equal to <=
#obj.__gt__(self, outro_objeto) - greater than >
#obj.__ge__(self, outro_objeto) - greater than or equal to >=
#obj.__iadd__(self, outro_objeto) - in-place addition +=
#onj.__isub__(self, outro_objeto) - in-place subtract -=
#obj.__add__(self, outro_objeto) - addition +

#boa pratica: colocar '_' invés de i no for loop se o i não estiver sendo utilizado.


