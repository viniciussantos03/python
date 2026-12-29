valor = input('Digite algo: ')
tipo = (type(valor))
alpha = valor.isalpha()
numero = valor.isnumeric()
alnum = valor.isalnum()
maiusculo = valor.isupper()

print('o valor digitado é do tipo {}, alpha? {}, numero? {}, alnum? {}, maiúsculo?, {}'.format(tipo, alpha, numero, alnum, maiusculo))