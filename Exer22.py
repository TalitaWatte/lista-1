# O Bug do Chapéu: Melhore o exercício anterior. Adicione um else poderoso no final para o caso de o usuário 
# digitar "5" ou qualquer letra errada, fazendo o chapéu responder: "Hmm, escolha inválida. O Chapéu está confuso!".

preferencia = int(input("Você prefere: 1-Livros, 2-Esportes, 3-Natureza, 4-Pegadinhas" ))

if preferencia == 1:
    print("Você foi selecionado para a casa Corvinal!")     
elif preferencia == 2:
    print("Você foi selecionado para a casa Grifinória!")
elif preferencia == 3:
    print("Você foi selecionado para a casa Lufa-Lufa!")
elif preferencia == 4:
    print("Você foi selecionado para a casa Sonserina!")
else:
    print("Hmm, escolha inválida. O Chapéu está confuso!")