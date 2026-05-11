#Funções matemáticas
#soma a + b
def soma(a, b):
    return a + b
#Subtrai a - b
def subtracao(a , b):
    return a - b
#Divide a / b
def divisao(a, b):
    return a / b
#Multiplica a * b
def multiplicacao(a, b):
    return a * b
#Menu de operadores
def operador():
    #Loop responsável por validar a escolha do operador
    while True:
        print('___Operadores___')
        print('1. Soma;')
        print('2. Subtração;')
        print('3. Divisão;')
        print('4. Multiplicação;')
        opcao = input('Escolha uma opção de operador: ')
        #Validação da opção escolhida
        if opcao in ['1' ,'2' ,'3' ,'4']:
            return opcao
        else:
            print('Opcao inválida, tente novamente...')

#interface inicial
print('*='*15)
print('         Calculadora')
print('*='*15)

a = int(input('Digite o 1° valor: '))
b = int(input('Digite o 2° valor: '))

#Escolha do operador
opcao = operador()


if opcao == "1":
    print('Resultado:', end=' ');  print(soma(a, b))
elif opcao == "2":
    print('Resultado:', end=' '); print(subtracao(a, b))
elif opcao == "3":
    #tratamento para impedir divisão por zero
    try: 
        print('Resultado:', end=' '); print(divisao(a, b))
    except ZeroDivisionError:
        print('Divisão por zero não e permitida')
elif opcao == "4":
    print('Resultado:', end=' '); print(multiplicacao(a, b))
