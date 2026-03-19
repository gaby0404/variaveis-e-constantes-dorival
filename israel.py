"""
nota = float(input("Digite a sua nota entre 0 a 10:"))

if nota >= 7.0:
    print("Aprovado")

    #Mostrar o aninhamento dos ifs
if nota >= 8.0:
    print("Sua nota é boa. Está acima da média!")

    print("")
    print("")

else:
    print("Você está Reprovado! Estude mais um pouco")
    print("")
    print("")
"""

"""
nota = float(input("Digite a sua nota entre 0 a 10:"))

if nota >= 7.0:
    print("Aprovado")

    if nota >= 8.0:

        if nota >= 9.0:

            print("Muito bom. Sua nota é Excelente!")
        else:
            print("Sua nota é boa. está acima da média!")

    else:
        print("Sua nota é Média!")

    print("")
    print("")

else:
    print("Você está Reprovado! Estude mais um pouco")
    print("")
    print("")
    """

"""
nota = float(input("Digite a sua nota entre 0 a 10:"))

if nota >= 9.0:
    print("Sua nota é Excelente")

elif nota >= 8.0:
    print("Sua nota é boa!")

elif nota >= 7.0:
    print("Sua nota é média.")

else:
    print("Sua nota é insuficiente. Estude mais!")
"""

"""
idade = int(input("Digite a sua idade:"))
if idade >= 18:
    print("Você é maior de idade.")
else:
    print("Você é menor de idade.")
"""

"""
nota = float(input("Digite a sua nota:"))
if nota >= 9.0:
    print("Excelente!")
elif (nota >= 7.0 and nota < 9.0):
    print("Boa")
elif (nota >= 5.0 and nota < 9.0):
    print("Média")
else:
    print("Insuficiente!")
"""

"""
#match
nota = float(input("Digite a sua nota:"))

match nota:
    case 9 | 10:
        print("Nota excelente. Aprovado!")
    case 8:
        print("Nota boa. Aprovado!")
    case 7:
        print("Nota média. Aprovado!")
    case _:
        print("Reprovado!")
"""

"""
num = float(input("Digite um número:"))
if num % 2 == 0:
    print("É par")
else:
    print("É impar")
if num % 3 == 0:
    print("É múltiplo de 3")
else:
    print("Não é múltiplo de 3")
if num % 5 == 0:
    print("É múltiplo de 5")
else:
    print("Não é múltiplo de 5")
"""

"""
num1 = float(input("Digite um número:"))
num2 = float(input("Digite um número:"))
if num1 == num2:
    print("Os números são iguais")
elif num1 > num2:
    print(f"{num1} é maior que {num2}")
else:
    print(f"{num2} é maior que {num1}")
"""

numero = int(input("Digite um número de 1 a 10:"))

match numero:
    case 1:
        print("Abrir arquivo")
    case 2:
        print("Salvar Arquivo")
    case 3:
        print("Fechar arquivo")
    case 4:
        print("Copiar")
    case 5:
        print("Colar")
    case 6:
        print("Recortar")
    case 7:
        print("Desfazer")
    case 8:
        print("Refazer")
    case 9:
        print("Imprimir")
    case 10:
        print("sair do programa")
    case _:
        print("Opção invalida")