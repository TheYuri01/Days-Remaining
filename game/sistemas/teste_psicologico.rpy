    # Teste de 10 perguntas aplicado pela Miyagi (Cap. 1).

init python:
    
        def calcular_perfil():
            if teste_sim > teste_nao:
                return "preso"
            elif teste_nao > teste_sim:
                return "buscar"
            return "conflito"

label teste_psicologico:

    $ teste_sim = 0
    $ teste_nao = 0
    $ teste_nenhum = 0

    #1
    m "Você tende a se deixar levar pelas emoções?"
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum dos dois":
            $ teste_nenhum += 1

    #2
    m "Você é facilmente influenciado pelos outros?"
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum dos dois":
            $ teste_nenhum += 1

    #3

    m "Você gosta de lugares movimentados?"
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum dos dois":
            $ teste_nenhum += 1

    #4

    m "Você gosta de ser o centro das atenções?"
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum dos dois":
            $ teste_nenhum += 1

    #5
    m "Você quase nunca tem dúvidas das escolhas que fez? "
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum dos dois":
            $ teste_nenhum += 1

    #6
    m " Você ainda se incomoda com erros que cometeu no passado? "
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum dos dois":
            $ teste_nenhum += 1

    #7
    m "Quando alguém tem uma opinião positiva sobre você, você se pergunta quanto tempo levará até que essa pessoa se decepcione?"
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum dos dois":
            $ teste_nenhum += 1

    #8
    m "Mesmo um erro pequeno pode fazer com que você duvide das suas habilidades e do seu conhecimento?"
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum dos dois":
            $ teste_nenhum += 1

    #9
    m "Você finge ser quem não é para os outros? "
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum dos dois":
            $ teste_nenhum += 1

    #10
    
    m "Você acredita que tudo vai dar certo a seu favor?"
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum dos dois":
            $ teste_nenhum += 1

    $ perfil_teste = calcular_perfil()
    return

label mostrar_laudo:

    if perfil_teste == "buscar":
        m "Buscar o que não tem resposta"
        m "Você tem inclinação para refletir profundamente sobre as coisas. Incapaz de encontrar satisfação nas respostas fornecidas pelos outros, você se sente impelido a buscar as suas próprias."
        m "Você gosta de momentos a sós para pensar, enquanto parece ter uma tendência a se sentir desconfortável perto de outras pessoas."
        m "Além disso, você tem uma forte preferência pela sua própria maneira de pensar, o que significa que pode ser bastante inflexível."
    if perfil_teste == "preso":
        m "Preso ao Pessimismo"
        m "Você não é muito sensível à negatividade?"
        m "Deve estar bastante deprimido neste momento e se sentindo uma verdadeira vítima."
        m "Além disso, você reluta em confrontar o passado. Não é o presente que deseja rejeitar, mas aquilo que já aconteceu:uma realidade que já não pode ser desfeita."
        m "No seu caso, talvez seja melhor simplesmente aceitar o que aconteceu, sem enxergar os acontecimentos sob uma perspectiva totalmente positiva ou negativa."
    else:
        m "Conflito Psicológico"
        m "Se as emoções têm direções, então as suas parecem soprar ao vento, primeiro voltadas firmemente para dentro, depois oscilado violentamente para fora."
        m "Às vezes, você é pessimista e egocêntrico. Em seguida, torna-se crítico e agressivo."
        m "Também é possível dizer que existe uma incoerência e contradição entre como ages publicamente e quando estás a sós."
        m "Você deve estar se sentindo terrivelmente cansado."

    return