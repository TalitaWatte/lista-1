# A Máquina do Tempo: Peça para o usuário digitar um ano. if ano for menor que 1500: "Você encontrou dinossauros ou cavaleiros!". 
# elif ano menor que 2000: "Você está no século passado!". elif ano igual a 2026: "Você está no presente!". 
# else: "Você está no futuro com os carros voadores!"

ano = int(input("Digite um ano: "))
if ano < 1500:  
    print("Você encontrou dinossauros ou cavaleiros!")
elif ano < 2000:
    print("Você está no século passado!")
elif ano == 2026:
    print("Você está no presente!")
else:
    print("Você está no futuro com os carros voadores!")
    