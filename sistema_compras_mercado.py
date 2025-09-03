"""
Programa que solicite o nome e preço de cinco produtos
armazene os nomes dos produtos numa lista
armazene os preços dos produtos numa tupla
exiba tabela com o nome do produto e o preço de cada um
calcule e exiba o preço total dos produtos
"""

produtos = []
preco_produtos = []

#Função para calcular a soma total de uma tupla de precos
def calcular_total(precos):
    return sum(precos)

#Solicita o nome dos produtos
for i in range(5):
    nome_produto = input(f"Digite o nome do {i + 1}º produto: ") 
    produtos.append(nome_produto) 

    #Solicita as precos e armazena numa tupla -- dentro do looping
    preco_produto = float(input(f"Digite o preço do {i + 1}º produto: R$"))
    preco_produtos.append(preco_produto) #Acrescenta as precos em tuplas na lista de precos dos produtos

preco_produtos = tuple(preco_produtos)

#Exibição dos resultados
print("\nProdutos | Preços ")
for i in range(5):
    print(f"{produtos[i]} | R${preco_produtos[i]:.2f}")

total = calcular_total(preco_produtos)
print(f"\nO total da compra de {len(produtos)} produtos foi de R${total:.2f}")
    
