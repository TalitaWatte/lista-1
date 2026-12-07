# A Senha Sensível (Caps Lock): Peça a senha secreta.  Adicione um elif para testar se o usuário digitou a senha certa,
# mas toda em MAIÚSCULAS, e imprima um aviso: "Quase! Mas você gritou a senha (Caps Lock). Tente minúsculas."

senha = input("Digite a senha secreta: ")
if senha == "aluses42":
    print("Senha correta! Acesso permitido.")
elif senha == "ALUSES42":
    print("Quase! Mas você gritou a senha (Caps Lock). Tente minúsculas.")      
