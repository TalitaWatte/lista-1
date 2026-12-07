# O Sistema Escolar (Calculadora de Notas): Peça as notas de duas provas. Calcule a média. 
# Se a média for >= 7, Aprovado. Se for >= 5 e < 7, Recuperação. Se for < 5, Reprovado. Mostre a média e o veredito.

nota1 = float(input("Digite a nota da primeira prova: "))
nota2 = float(input("Digite a nota da segunda prova: "))
media = (nota1 + nota2) / 2
if media >= 7:
    print(f"Média: {media}. Aprovado!")
elif 5 <= media < 7:
    print(f"Média: {media}. Recuperação.")
else:
    print(f"Média: {media}. Reprovado.")
    