# 1. DECLARAÇÃO DE PERSONAGENS
# Aqui definimos os personagens que vão falar. O 'color' muda a cor do nome deles na caixa de diálogo.
define k = Character("Kusunoki", color="#6a8caf")
define m = Character("Miyagi", color="#c45c7b")

# 2. VARIÁVEIS DE MECÂNICAS (Passagem de tempo e Afinidade)
# O comando 'default' cria variáveis que o jogo vai lembrar e salvar.
default dias_restantes = 90
default afinidade_miyagi = 0

# 3. INÍCIO DO JOGO
# O 'label start' é onde o jogo começa a rodar quando o jogador clica em "Novo Jogo".
label start:

    # O comando 'scene' limpa a tela e coloca um fundo. 
    # (Nota: Vocês precisarão colocar uma imagem chamada "bg quarto.jpg" na pasta 'images')
    scene bg quarto escuro
    with fade # 'with fade' faz uma transição suave escurecendo a tela.
    play music "audio/musica.mp3"

    "Minha vida não tinha perspectiva alguma. Pelo menos, não para mim."
    "Foi por isso que tomei a decisão de vender todo o tempo que me restava."
    "Agora, tenho apenas três meses de vida."

    # 'show' exibe o personagem na tela.
    # (Nota: Adicionem uma imagem "miyagi normal.png" na pasta 'images')
    show miyagi normal at center 
    with dissolve # Transição suave de aparecimento.

    m "Prazer. Meu nome é Miyagi. Fui designada como sua observadora pelos próximos três meses."
    m "Minha função é apenas acompanhá-lo até os seus últimos dias. Por favor, aja normalmente."

    k "Tanto faz. Eu só quero ficar na minha."

    # 4. MECÂNICA: PASSAGEM DE TEMPO
    # Usamos o sinal '$' para fazer operações matemáticas com as variáveis no Ren'Py.
    $ dias_restantes -= 1
    
    # Podemos mostrar o valor de uma variável no texto usando colchetes [ ]
    "Um dia se passou no silêncio do apartamento..."
    "Dias restantes: [dias_restantes]"

    scene bg rua
    with fade
    show miyagi normal at center
    stop music

    m "Você não vai sair de casa hoje? O tempo está passando."

    # 5. MECÂNICA: ESCOLHA DE DIÁLOGOS
    # O comando 'menu' cria botões clicáveis para o jogador tomar decisões.
    menu:
        "O que eu devo responder?"

        "Não tenho motivo para sair.":
            # Rota 1: Resposta fria
            k "Não tenho motivo para sair. Minha vida já acabou de qualquer forma."
            m "Entendo. Mas me parece um desperdício da sua parte."
            $ afinidade_miyagi -= 1 # Diminui a afinidade

        "Acho que podemos dar uma volta.":
            # Rota 2: Resposta amigável
            k "Acho que podemos dar uma volta. Quer vir comigo?"
            m "É o meu trabalho. Eu tenho que ir com você de qualquer jeito."
            "Ela pareceu levemente surpresa, mas aceitou."
            $ afinidade_miyagi += 1 # Aumenta a afinidade

    # 6. MECÂNICA: CONSEQUÊNCIA DAS ESCOLHAS (If / Else)
    # Aqui o jogo checa como está a relação deles baseada na escolha anterior.
    if afinidade_miyagi > 0:
        "Talvez a companhia dela não seja tão ruim assim..."
        "Sinto que algo pode mudar nesses últimos dias."
    else:
        "Acho que esses serão os três meses mais longos e solitários da minha vida."
        "Ela é apenas uma vigilante, afinal."

    # Fim da demonstração Alpha
    "Fim da Versão Alpha."

    # O comando 'return' encerra o jogo e volta para o Menu Principal.
    return
