# Segurança Dupla (If Aninhado): Crie um sistema bancário. 
# Primeiro, ele pede a senha de letras. Se acertar, ele pede o PIN de 4 números. 
# Só imprima "Acesso ao Cofre Liberado" se ele acertar as duas coisas (uma dentro da outra).

senha_l = input("Qual é a senha? ")
senha_p = ()

if senha_l == "STABILO":
    senha_p = int(input("Qual é o PIN? "))
    if senha_p == 5316:
        print("Acesso ao Cofre Liberado")
    else:
        print("Senha Incorreta")
else:
    print("Senha Incorreta")