"""
#Exercício1
arquivos = int(input("Qual a quantidade de arquivos?:"))
tamanho_medio = float(input("Qual o tamanho médio de cada arquivo em MB?:"))
multiplicaçao = arquivos * tamanho_medio
total = multiplicaçao/1024
print("O espaço ocupado em GB é:", total)
"""

""""
#Exercício 2
tempo = int(input("Qual o tempo para imprimir uma peça (em minutos)?:"))
quantidade_peças = int(input("Qual a quantidade de peças produzidas?:"))
multiplicacao = tempo * quantidade_peças
print(multiplicacao)
horas = quantidade_peças/60
print("O tempo em horas é:", horas)
"""

"""
#Exercício 3
preço = float(input("Qual o preço do produto?:"))
frete = float(input("Qual o frete para esse produto?:"))
quantidade = int(input("Quantos produtos comprou?:"))
multiplicacao = preço * quantidade
soma = multiplicacao + frete
print("O valor da compra é:", soma)
"""

"""
#Exercício 4
velocidade = float(input("Qual a velocidade da internet em Mbps?:"))
tempo = int(input("Qual o tempo de download em segundos?:"))
multiplicacao = velocidade * tempo
print("o total de dados transferidos em megabits é:", multiplicacao)
"""

"""
#Exercício 4 - valor * desenvolvedores
preco = float(input("Qual o valor de uma licença?:"))
desenvolvedores = int(input("Qual a quantidade de desenvolvedores?:"))
multiplicacao = preco * desenvolvedores
print("O custo total das licenças é:", multiplicacao)
"""

"""
#Exercício 6
memoria = float(input("Qual a quantidade de memória RAM (em GB) de cada computador?:"))
numero = int(input("Qual a quantidade de computadores?:"))
gb = memoria * numero
print("A quantidade total de memória disponível no laboratório em GB é de: ", gb)
"""

"""
#Exercício 7
pecas = int(input("Qual a quantidade de peças montadas por minuto?:"))
tempo = int(input("Qual é o tempo de operação em minutos?:"))
total = pecas * tempo
print(total)
"""

"""
#Exercício 8
cameras = int(input("Qual a quantidade de cameras?:"))
preco = float(input("Qual o preço de cada câmera:"))
custo = float(input("Qual o custo de instalação por câmera:"))
multiplicar1 = cameras * preco
multiplicar2 = cameras * custo
soma = multiplicar1 + multiplicar2
print(soma)
"""

"""
#Exercício 9
tamanho = float(input("Qual o tamanho de cada arquivo em MB?:"))
quantidade = int(input("Qual a quantidade de arquivos?:"))
multiplicar = tamanho * quantidade
dividir = (multiplicar / 1024)
print(dividir)
"""

"""
#Exercício 10
valor = float(input("Qual o valor mensal?:"))
quantidade = float(input("Quantidade de meses contratados:"))
total = valor * quantidade
print(total)
"""

"""
#Exercício 11
tempo = float(input("Qual o tempo de execução de uma tarefa (em segundos)?"))
quantidade = int(input("Qual a quantidade de a tarefas executadas?:"))
min1 = tempo * quantidade
print(min1)
min2 = min1/60
print(min2)
"""

"""
#Exercício 12
comprimento = float(input("Qual o comprimento do cabo (em metros)?"))
quantidade = int(input("Qual a quantidade de cabos comprados?"))
total = comprimento * quantidade
print(total)
"""

"""
#Exercício 13
tamanho = float(input("Qual o tamanho médio de um log em MB?"))
dia = int(input("Quantos logs são gerados por dia?"))
total = dia * tamanho
print(total)
"""

"""
#Exercício 14
paginas = int(input("Quantas páginas são impressas por minuto?"))
tempo = float(input("Quanto tempo de impressão em minutos?"))
total = tempo * paginas
print(total)
"""

"""
#Exercício 15
horas = float(input("Quantas horas trabalha por dia?"))
quantidade = int(input("Qual a quantidade de dias do projeto?"))
total = horas * quantidade
print(total)
"""

"""
#Exercício 16
consumo = float(input("Qual o consumo de energia de um servidor (em watts)?"))
quantidade = int(input("Qual a quantidade de servidores?"))
total = consumo * quantidade
print(total)
"""

"""
#Exercício 17
capacidade = float(input("Qual a capacidade de um HD em TB?"))
quantidade = int(input("Qual a quantidade de HDs?"))
total = capacidade * quantidade
print(total)
"""

"""
#Exercício 18
acessos = float(input("Quantos acessos ocorrem por minuto?"))
quantidade = float(input("Qual a quantidade de minutos monitoradas?"))
total = acessos * quantidade
print(total)
"""

"""
#Exercício 19
largura = float(input("Qual a largura da tela?"))
altura = float(input("Qual a altura da tela?"))
area = largura * altura
print(area)
"""

"""
#Exercício 20
base = int(input("Informe um valor base:"))
expoente = int(input("Informe um expoente:"))
potencia = base**expoente
print(potencia)
"""

"""
#Exercício 21
# Leitura dos lados
a = float(input())
b = float(input())
c = float(input())

# Verifica se forma triângulo
if a + b > c and a + c > b and b + c > a:

    # Tipo do triângulo
    if a == b == c:
        print("Equilatero")
    elif a == b or a == c or b == c:
        print("Isosceles")
    else:
        print("Escaleno")

    # Fórmula de Heron
    s = (a + b + c) / 2
    area = (s * (s - a) * (s - b) * (s - c)) ** 0.5

    print(area)

else:
    print("Nao forma triangulo")
"""

