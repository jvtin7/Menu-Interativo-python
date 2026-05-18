

def opção1():
    numeros = []
    for i in range(10):
        num = int(input('Digite um número inteiro: '))
        numeros.append(num)

    print('Números digitados:', numeros)
    print('Maior valor:', max(numeros))
    print('Menor valor:', min(numeros))


def opção2():
    numeros = []
    for i in range(15):
        num = int(input('Digite um número inteiro: '))
        numeros.append(num)

    pares = [num for num in numeros if num % 2 == 0]
    impares = [num for num in numeros if num % 2 != 0]

    print('Números digitados:', numeros)
    print('Números pares:', pares)
    print('Números ímpares:', impares)


def opção3():
    numeros = []
    for i in range(8):
        num = int(input('Digite um número inteiro: '))
        numeros.append(num)

    print('Números digitados:', numeros)
    num_verificar = int(
        input('Digite um número para verificar se está presente na lista: '))

    if num_verificar in numeros:
        print('O número {num_verificar} está presente na lista.')
    else:
        print('O número {num_verificar} não está presente na lista.')


def opção4():
    numeros = []
    for i in range(10):
        num = int(input('Digite um número inteiro: '))
        numeros.append(num)

    print('Números digitados:', numeros)
    num_remover = int(input('Digite um número para remoção: '))

    if num_remover in numeros:
        while num_remover in numeros:
            numeros.remove(num_remover)
        print('Número removido. Lista atualizada:', numeros)
    else:
        print('O número {num_remover} não existe na lista.')


def opção5():
    numeros = []
    for i in range(20):
        num = int(input('Digite um número inteiro: '))
        numeros.append(num)

    positivos = sum(1 for num in numeros if num > 0)
    negativos = sum(1 for num in numeros if num < 0)
    zeros = sum(1 for num in numeros if num == 0)

    print('Números digitados:', numeros)
    print('Quantidade de números positivos:', positivos)
    print('Quantidade de números negativos:', negativos)
    print('Quantidade de números iguais a zero:', zeros)


def opção6():
    lista1 = []
    lista2 = []

    print('Digite 5 números para a primeira lista:')
    for i in range(5):
        num = int(input('Número: '))
        lista1.append(num)

    print('Digite 5 números para a segunda lista:')
    for i in range(5):
        num = int(input('Número: '))
        lista2.append(num)

    comuns = set(lista1) & set(lista2)
    exclusivos_lista1 = set(lista1) - set(lista2)
    exclusivos_lista2 = set(lista2) - set(lista1)

    print('Números que aparecem nas duas listas:', comuns)
    print('Números exclusivos da primeira lista:', exclusivos_lista1)
    print('Números exclusivos da segunda lista:', exclusivos_lista2)


def opção7():
    produtos = []
    for i in range(5):
        nome = input('Digite o nome do produto: ')
        preco = float(input('Digite o preço do produto: '))
        estoque = int(input('Digite a quantidade em estoque: '))
        produtos.append({'nome': nome, 'preco': preco, 'estoque': estoque})

    print('Produtos com estoque menor que 10:')
    for produto in produtos:
        if produto['estoque'] < 10:
            print("{produto['nome']} - Estoque: {produto['estoque']}")

    produto_mais_caro = max(produtos, key=lambda x: x['preco'])
    print(
        "Produto mais caro: {produto_mais_caro['nome']} - Preço: {produto_mais_caro['preco']}")


def opção8():
    numeros = []
    for i in range(12):
        num = int(input('Digite um número inteiro: '))
        numeros.append(num)

    print('Números digitados:', numeros)
    print('Números em ordem crescente:', sorted(numeros))
    print('Números em ordem decrescente:', sorted(numeros, reverse=True))

    pares = sum(1 for num in numeros if num % 2 == 0)
    impares = sum(1 for num in numeros if num % 2 != 0)

    print('Quantidade de números pares:', pares)
    print('Quantidade de números ímpares:', impares)


def main():
    while True:
        print('-' * 20)
        print('Menu Interativo')
        print('-' * 20)
        print()
        print('opções: ')
        print('1 - opção 1')
        print('2 - opção 2')
        print('3 - opção 3')
        print('4 - opção 4')
        print('5 - opção 5')
        print('6 - opção 6')
        print('7 - opção 7')
        print('8 - opção 8')
        print('0 - sair')

        resp = int(input('Digite a opção desejada: '))
        if resp == 1:
            opção1()
        elif resp == 2:
            opção2()
        elif resp == 3:
            opção3()
        elif resp == 4:
            opção4()
        elif resp == 5:
            opção5()
        elif resp == 6:
            opção6()
        elif resp == 7:
            opção7()
        elif resp == 8:
            opção8()
        elif resp == 0:
            print('Saindo do programa...')
            break
        else:
            print('Opção inválida. Tente novamente.')


main()
