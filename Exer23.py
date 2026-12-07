# Seletor de Classes RPG: Faça duas perguntas. 1: "Prefere atacar de longe (1) ou de perto (2)?". 
# Dentro do primeiro if (longe), pergunte "Magia (A) ou Arco (B)?" para definir Mago ou Arqueiro. 
# Dentro do else (perto), pergunte "Espada (A) ou Adagas (B)?" para definir Guerreiro ou Assassino. (Lógica de If aninhado).

distancia = int(input("Prefere atacar de longe (1) ou de perto (2)? "))

if distancia == 1:
    escolha = input("Magia (A) ou Arco (B)? ")
    if escolha == "A":
        print("Você é um Mago!")
    elif escolha == "B":
        print("Você é um Arqueiro!")
    else:
        print("Escolha inválida. Digite A ou B.")
else:
    escolha = input("Espada (A) ou Adagas (B)? ")
    if escolha == "A":
        print("Você é um Guerreiro!")
    elif escolha == "B":
        print("Você é um Assassino!")
    else:
        print("Escolha inválida. Digite A ou B.")