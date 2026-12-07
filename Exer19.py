# Caixa Eletrônico da Mesada: O pai deu a mesada, mas perguntou: "Você tirou nota A em matemática?". 
# Se a resposta for "sim", a mesada recebe um bônus de 20 moedas. Se for "não", recebe apenas o valor normal. Imprima o total final.

mesada = float(input("Qual é o valor da sua mesada? "))
nota = input("Você tirou nota A em matemática? (sim/não) ")     

if nota == "sim":
    mesada += 20
    print(f"O total final da sua mesada é de {mesada} moedas.")
else:
    print(f"O total final da sua mesada é de {mesada} moedas.") 