def notas(*notas, sit=False):
    """
    função calculadora de média e situação
    :param notas: as notas do aluno
    :param sit: se quer ver a situação (True ou False)
    :return: Retorna o dicionário que guardou todos os valores essenciais
    """
    dicionário = {
    }
    maior = menor = media = 0
    for i, nota in enumerate(notas):
        media += nota
        if i == 0:
            maior = nota
            menor = maior
        else:
            if nota > maior:
                maior = nota
            if nota < menor:
                menor = nota
    media /= len(notas) if len(notas) > 0 else 1
    dicionário['Total'] = len(notas)
    dicionário['Maior'] = maior
    dicionário['Menor'] = menor
    dicionário['Media'] = media
    if sit:
        if media >= 7:
            dicionário['situação'] = 'Boa'
        else:
            dicionário['situação'] = 'Ruim'
        return dicionário
    else:
        return dicionário


print(notas(2, 3, 4, 4, 4, 4, 4, False))

#a minha função ficou bem mais longa pir causa do for, mas a linha de racicínio foi a mesma