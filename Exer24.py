#  O Termômetro de Humor: Pergunte ao usuário uma cor (Azul, Amarelo, Vermelho). 
# O sistema deve responder como ele está se sentindo usando elif (Ex: Azul = Calmo, Vermelho = Zangado).

cor = input("Digite uma cor (Azul, Amarelo, Vermelho): ")

if cor == "Azul":
    print("Você está se sentindo calmo.")
elif cor == "Amarelo":
    print("Você está se sentindo animado.")
elif cor == "Vermelho":
    print("Você está se sentindo zangado.")
else:
    print("Cor inválida. Escolha Azul, Amarelo ou Vermelho.")