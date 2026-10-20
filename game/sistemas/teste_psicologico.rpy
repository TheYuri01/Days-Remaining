    # Teste de 10 perguntas aplicado pela Miyagi (Cap. 1).

init python:
    
        def calcular_perfil():
            if teste_sim > teste_nao:
                return "extrovertido"
            return "introvertido"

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
        "Nenhum":
            $ teste_nenhum += 1

    #2
    m "Você é facilmente influenciado pelos outros?"
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum":
            $ teste_nenhum += 1

    #3

    m "Você gosta de lugares movimentados?"
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum":
            $ teste_nenhum += 1

    #4

    m "Você gosta de ser o centro das atenções?"
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum":
            $ teste_nenhum += 1

    #5
    m "Você quase nunca tem dúvidas das escolhas que fez? "
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum":
            $ teste_nenhum += 1

    #6
    m " Você ainda se incomoda com erros que cometeu no passado? "
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum":
            $ teste_nenhum += 1

    #7
    m "Quando alguém tem uma opinião positiva sobre você, você se pergunta quanto 
    tempo levará até que essa pessoa se decepcione?"
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum":
            $ teste_nenhum += 1

    #8
    m " Mesmo um erro pequeno pode fazer com que você duvide das suas habilidades e 
    do seu conhecimento?"
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum":
            $ teste_nenhum += 1

    #9
    m "Você finge ser quem não é para os outros? "
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum":
            $ teste_nenhum += 1

    #10
    
    m "Você acredita que tudo vai dar certo a seu favor?"
    menu:
        "Sim":
            $ teste_sim += 1
        "Não":
            $ teste_nao += 1
        "Nenhum":
            $ teste_nenhum += 1

    $ perfil_teste = calcular_perfil()
    return

label mostrar_laudo:

    if perfil_teste == "introvertido":
        m "Buscar o que não tem resposta"
        m "Você tem inclinação para refletir profundamente sobre as coisas. Incapaz de encontrar satisfação nas respostas fornecidas pelos outros, você se sente impelido a buscar as suas próprias.\n\nVocê gosta de momentos a sós para pensar, enquanto parece ter uma tendência a se sentir desconfortável perto de outras pessoas.\n\nAlém disso, você tem uma forte preferência pela sua própria maneira de pensar, o que significa que pode ser bastante inflexível."
    else:
        m "Ansiedade transformada em agressividade"
        m "Adotas uma postura agressiva e dominante para esconder a tua própria fraqueza. Parece que preferes desvalorizar os teus oponentes com dominação e um complexo de superioridade como armas. Não podes simplesmente usar a ansiedade como desculpa para fazeres o que quiseres...\n\nTambém se pode dizer que a mudança entre o teu estado maníaco quando estás com os outros e a tua depressão em privado estão numa justaposição drástica."

    return