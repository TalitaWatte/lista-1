# A Feira de Poções Múltiplos Produtos: Mostre um menu com 3 poções e preços diferentes. 
# Peça para o usuário digitar 1, 2 ou 3. Use if/elif/else para calcular o valor da compra baseado na escolha.

print("Bem-vindo à Feira de Poções Múltiplos Produtos!")
print("Escolha uma poção:")     
print("1. Poção de Cura - R$ 10,00")
print("2. Poção de Invisibilidade - R$ 15,00")
print("3. Poção de Força - R$ 20,00")

escolha = int(input("Digite o número da poção que você deseja comprar: "))

if escolha == 1:
    print("Você escolheu a Poção de Cura - R$ 10,00")
elif escolha == 2:
    print("Você escolheu a Poção de Invisibilidade - R$ 15,00")
elif escolha == 3:
    print("Você escolheu a Poção de Força - R$ 20,00")
else:
    print("Opção inválida. Por favor, escolha uma opção válida.")