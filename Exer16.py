# O Jogo Novo: Pergunte o valor da mesada guardada e o preço de um jogo que o aluno quer. 
# Se o valor for suficiente, calcule e mostre o troco. Senão, diga exatamente quanto dinheiro falta.

mesada = float(input("Qual é o valor da sua mesada? "))
preco_jogo = float(input("Qual é o preço do jogo que você quer? "))

if mesada >= preco_jogo:
    troco = mesada - preco_jogo
    print(f"Você tem dinheiro suficiente! Seu troco é de R$ {troco}.")
else:
    falta = preco_jogo - mesada
    print(f"Você não tem dinheiro suficiente. Faltam R$ {falta}.")

