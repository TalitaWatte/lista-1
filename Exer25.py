# O Guru dos Animais: Pergunte a idade do aluno e se ele prefere gatos ou cachorros. 
# Crie 4 respostas possíveis combinando os dados (Ex: "Jovem e prefere gatos", "Adulto e prefere cachorros", etc).

idade = int(input("Qual é a sua idade? "))
preferencia = input("Você prefere gatos ou cachorros? ")    

if idade < 18:
    if preferencia == "gatos":
        print("Jovem e prefere gatos.")
    elif preferencia == "cachorros":
        print("Jovem e prefere cachorros.")
    else:
        print("Preferência inválida.")
else:
    if preferencia == "gatos":
        print("Adulto e prefere gatos.")
    elif preferencia == "cachorros":
        print("Adulto e prefere cachorros.")
    else:
        print("Preferência inválida.")