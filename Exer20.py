# A Cantina Inflacionada: Crie um sistema onde o usuário informa o dinheiro que tem e escolhe
# Lanche (R$ 15), Suco (R$ 8) ou Combo (R$ 20). O sistema deve usar o elif para identificar a escolha, 
# verificar se o dinheiro dá para pagar, e liberar ou negar a venda.


dinheiro = float(input("Quanto dinheiro você tem? R$ "))
print("Escolha uma opção:") 
print("1. Lanche - R$ 15,00")   
print("2. Suco - R$ 8,00")
print("3. Combo - R$ 20,00")
escolha = int(input("Digite o número da opção que você deseja comprar: "))
if escolha == 1:
    if dinheiro >= 15:
        troco = dinheiro - 15
        print(f"Você comprou um Lanche! Seu troco é de R$ {troco}.")
    else:
        falta = 15 - dinheiro
        print(f"Você não tem dinheiro suficiente para comprar o Lanche. Faltam R$ {falta}.")
        