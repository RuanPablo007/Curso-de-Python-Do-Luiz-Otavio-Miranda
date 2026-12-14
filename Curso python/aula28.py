"""
Exercício
Peça ao usuário para digitar seu nome
Peça ao usuário para digitar sua idade
Se nome e idade forem digitados:
    Exiba:
        Seu nome é {nome}
        Seu nome invertido é {nome invertido}
        Seu nome contém (ou não) espaços
        Seu nome tem {n} letras
        A primeira letra do seu nome é {letra}
        A última letra do seu nome é {letra}
Se nada for digitado em nome ou idade: 
    exiba "Desculpe, você deixou campos vazios."
"""

n = input('Digite seu nome: ')
i = input('Digite sua idade: ')

if len(n) >= 1 and len(i) >= 1:
    print(f'Seu nome é: {n}')
    print(f'Seu nome invertido é: {n[: :-1]}')
    if ' ' in n:
        print('Seu nome tem espaços')
    else:
        print('Seu nome não tem espaços')

    print(f'A primeira letra do seu nome é: {n[0]}')
    print(f'A ultima letra do seu nome é: {n[-1]}')
else:
    print('Desculpe, você deixou campos vazios.')