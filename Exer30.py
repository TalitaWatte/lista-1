# O DESAFIO FINAL - A Taverna do Dragão: Crie um super-sistema que une todos os temas!
# - Passo 1: Pede a Senha Secreta para entrar na Taverna. (Se errar, o programa acaba ali mesmo).
# - Passo 2: Se entrar, verifica a Idade (Se menor de 13, ganha suco de uva; se maior, ganha Poção Mágica).
# - Passo 3: O Taverneiro faz uma pergunta de Personalidade para escolher qual item te vender.
# - Passo 4: Usa a Calculadora de Mesada para ver se você tem ouro suficiente para comprar o item sorteado no Passo 3.

# O DESAFIO FINAL - A Taverna do Dragão: Crie um super-sistema que une todos os temas!
# - Passo 1: Pede a Senha Secreta para entrar na Taverna. (Se errar, o programa acaba ali mesmo).
# - Passo 2: Se entrar, verifica a Idade (Se menor de 13, ganha suco de uva; se maior, ganha Poção Mágica).
# - Passo 3: O Taverneiro faz uma pergunta de Personalidade para escolher qual item te vender.
# - Passo 4: Usa a Calculadora de Mesada para ver se você tem ouro suficiente para comprar o item sorteado no Passo 3.

# A Taverna do Dragão

senha = input("Digite a senha secreta para entrar na Taverna: ")

if senha == "TavernaSecreta":
    idade = int(input("Qual é a sua idade? "))
    if idade < 13:
        print("Você ganhou um suco de uva!")
    else:
        print("Você ganhou uma Poção Mágica!")

    personalidade = input("Qual é a sua personalidade? (Corajoso, Inteligente, Amigável) ")

    preco = 0

    if personalidade == "Corajoso":
        item = "Espada de Fogo"
        preco = 50
    elif personalidade == "Inteligente":
        item = "Livro de Feitiços"
        preco = 30
    elif personalidade == "Amigável":
        item = "Capa da Invisibilidade"
        preco = 40
    else:
        print("Personalidade desconhecida. Você não pode comprar nada.")

    if preco > 0:
        mesada = float(input("Quanto ouro você tem? "))
        if mesada >= preco:
            troco = mesada - preco
            print(f"Você comprou o {item}! Seu troco é de {troco} moedas de ouro.")
        else:
            falta = preco - mesada
            print(f"Você não tem ouro suficiente para comprar o {item}. Faltam {falta} moedas de ouro.")
else:
    print("Senha errada. Você não pode entrar na Taverna.")