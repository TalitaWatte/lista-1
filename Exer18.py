# Imposto do Reino: Peça o valor do tesouro do herói. Se o tesouro for maior que 1000 moedas, o rei cobra uma taxa de 10% 
# (calcule a matemática e mostre o desconto). Se for menor ou igual a 1000, o herói não paga imposto.

tesouro = float(input("Qual é o valor do seu tesouro? "))   
if tesouro > 1000:
    imposto = tesouro * 0.10
    valor_final = tesouro - imposto
    print(f"O valor do imposto é de {imposto} moedas. O valor final do tesouro após o imposto é de {valor_final} moedas.")
else:
    print("Você não precisa pagar imposto.")