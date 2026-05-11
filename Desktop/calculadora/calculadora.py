def soma(a, b):
    return a + b

def subtracao(a , b):
    return a - b

def divisao(a, b):
    return a / b

def multiplicacao(a, b):
    return a * b

def operador():
    while True:
        print('___Operadores___')
        print('1. Soma;')
        print('2. Subtração;')
        print('3. Divisão;')
        print('4. Multiplicação;')
        opcao = input('Escolha uma opção de operador: ')

        if opcao in ['1' ,'2' ,'3' ,'4']:
            return opcao
        else:
            print('Opcao inválida, tente novamente...')

print('*='*15)
print('         Calculadora')
print('*='*15)

a = int(input('Digite o 1° valor: '))
b = int(input('Digite o 2° valor: '))

opcao = operador()


if opcao == "1":
    print('Resultado:', end=' ');  print(soma(a, b))
elif opcao == "2":
    print('Resultado:', end=' '); print(subtracao(a, b))
elif opcao == "3":
    try: 
        print('Resultado:', end=' '); print(divisao(a, b))
    except ZeroDivisionError:
        print('Divisão por zero não e permitida')
elif opcao == "4":
    print('Resultado:', end=' '); print(multiplicacao(a, b))
