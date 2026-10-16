#Tudo daqui será separado de acordo com a arquitetura já estabelecida
#Ponto de entrada (label start)

#Criação das variáveis

#Personagens
define k = Character("Kusunoki", color="#6a8caf")
define m = Character("Miyagi", color="#c45c7b")

#Dias/afinidade
default dias_restantes = 90
default afinidade_miyagi = 0

#Começo do jogo
label start:

    "Capítulo 1: Kusunoki (Dias restantes: 11.051 → 90)"
    with fade

    #Background
    scene bg quarto escuro
    with fade
    play music "audio/musica.mp3"

    #Sem variável = falas do narrador
    "Minha vida não tinha perspectiva alguma. Pelo menos, não para mim."
    "Foi por isso que tomei a decisão de vender todo o tempo que me restava."
    "Agora, tenho apenas três meses de vida."

    show miyagi normal at center 
    with dissolve

    #Com variável = falas de personagens
    m "Prazer. Meu nome é Miyagi. Fui designada como sua observadora pelos próximos três meses."
    m "Minha função é apenas acompanhá-lo até os seus últimos dias. Por favor, aja normalmente."

    k "Tanto faz. Eu só quero ficar na minha."

    $ dias_restantes -= 1
    
    "Um dia se passou no silêncio do apartamento..."
    "Dias restantes: [dias_restantes]"

    scene bg rua
    with fade
    show miyagi normal at center
    stop music

    m "Você não vai sair de casa hoje? O tempo está passando."

    #Escolhas
    menu:
        "O que eu devo responder?"

        "Não tenho motivo para sair.":
            k "Não tenho motivo para sair. Minha vida já acabou de qualquer forma."
            m "Entendo. Mas me parece um desperdício da sua parte."
            $ afinidade_miyagi -= 1

        "Acho que podemos dar uma volta.":
            k "Acho que podemos dar uma volta. Quer vir comigo?"
            m "É o meu trabalho. Eu tenho que ir com você de qualquer jeito."
            "Ela pareceu levemente surpresa, mas aceitou."
            $ afinidade_miyagi += 1

    #Lógica de afinidade de acordo com as escolhas
    if afinidade_miyagi > 0:
        "Talvez a companhia dela não seja tão ruim assim..."
        "Sinto que algo pode mudar nesses últimos dias."
    else:
        "Acho que esses serão os três meses mais longos e solitários da minha vida."
        "Ela é apenas uma vigilante, afinal."

    "Fim da Versão Alpha."

    #Volta para o menu do Renpy
    return
