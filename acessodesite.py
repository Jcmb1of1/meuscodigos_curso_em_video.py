from requests import get
try:
    acessível = get('https://pudim.com.br/')
    if acessível.status_code == 200:
        print('pudim está acessível!!')
except:
    print('Não consegui abrir pudim')