def palindrometador(n):
    rev = 0
    temp = n
    while temp > 0:
        if temp >= 1000:  # 1221
            rev += (temp % 10) * 1000  # 1000
            temp //= 10  # 122
        if temp >= 100:  # 122
            rev += (temp % 10) * 100  # temp = 122 % 10 * 100 = 1200
            temp //= 10
        if temp >= 10:
            rev += (temp % 10) * 10
            temp //= 10
        if temp < 10:
            rev += (temp % 10)
            temp //= 10
    print(rev, n)
    if n == rev:
        print('Palindromo')
    else:
        print('Não é um palindromo')