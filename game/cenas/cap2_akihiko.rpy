# Capítulo 2 - Akihiko (Dias restantes: 80 → 60)
# Foco: Amizade e reconhecimento
# Baseado no roteiro oficial (seção 4.2 do GDD revisado).
#
# ATENÇÃO: este arquivo contém apenas roteiro e apresentação visual.
# A lógica dos sistemas (seleção de palavras, laudo, tempo, dinheiro)
# é responsabilidade do módulo de sistemas e NÃO está implementada aqui.
# Os pontos de integração estão marcados com "# TODO sistema:".

# TODO: mover estas definições para core/personagens.rpy
define a = Character("Akihiko")
define aten = Character("Atendente")


label cap2_akihiko:

    # ------------------------------------------------------------------
    # 0. ABERTURA DO CAPÍTULO
    # ------------------------------------------------------------------

    $ set_dias(80)
    $ set_hora("AM 10:00")

    call screen tela_capitulo(2, "Akihiko")


    # ------------------------------------------------------------------
    # 1. DEITADO NO CHÃO — ESCOLHA DE 3 MÚSICAS
    # ------------------------------------------------------------------

    label cap2_abertura:

    stop music fadeout 2.0

    scene scene_background
    show bg apartamento at background_in_frame with fade

    play music "audio/music/lost_library.mp3" fadein 2.0

    "Kusunoki está deitado no chão do apartamento, olhando para o teto, com o fone de ouvido."

    "Eu já parei de tentar entender o mundo. Talvez, agora, eu ainda estivesse pagando o preço por isso."

    "A música chega ao fim."

    stop music fadeout 1.0

    "Ele continua deitado, imóvel, como se o peso do próprio corpo o prendesse ao chão."

    "Ele está tão sobrecarregado que não consegue fazer nada além disso."

    nvl clear

    "A música acabou."
    "Eu poderia colocar outra."
    "Mas escolher uma música já parece… demais."

    nvl clear

    # --- ESCOLHA DE MÚSICA (3 OPÇÕES) ---
    # Apenas ambientação sonora. Não altera o rumo da narrativa.

    menu:

        "Colocar a primeira faixa":
            $ musica_escolhida = "faixa_1"
            # TODO asset: substituir pela faixa real da Opção 1
            play music "audio/music/snow_valley.mp3" fadein 2.0
            "Ele aperta o play. Uma melodia lenta começa a tocar."

        "Colocar a segunda faixa":
            $ musica_escolhida = "faixa_2"
            # TODO asset: substituir pela faixa real da Opção 2
            play music "audio/music/by_your_side.mp3" fadein 2.0
            "Ele aperta o play. Uma melodia diferente começa a tocar."

        "Colocar a terceira faixa":
            $ musica_escolhida = "faixa_3"
            # TODO asset: substituir pela faixa real da Opção 3
            play music "audio/music/see_you_tomorrow.mp3" fadein 2.0
            "Ele aperta o play. Uma terceira melodia começa a tocar."

    "Ele fica ali, ouvindo, sem pressa de se levantar."

    nvl clear


    # ------------------------------------------------------------------
    # 2. A VARANDA E A FALSA NOTIFICAÇÃO
    # ------------------------------------------------------------------

    label cap2_varanda:

    stop music fadeout 2.0

    scene scene_background
    show bg apartamento at background_in_frame with dissolve
    $ set_hora("AM 10:30")

    "Em algum momento, ele se levanta e vai até a varanda."

    "O céu está claro, mas ele olha para ele como se estivesse nublado."

    k "Eu não sei o que fazer…"

    "Ele quer fazer algo, porque sabe que seu tempo é limitado."

    "Mas querer e conseguir são coisas diferentes."

    nvl clear

    "Ah… é isso… já se passaram dez dias."
    "É como se só tivesse passado dois dias, no máximo três dias… eu nem vi o tempo passar…"

    nvl clear

    "Akihiko."
    "Queria ter uma conversa despreocupada com você, como era antes."

    nvl clear

    $ set_hora("AM 11:00")

    "Ele pega o celular para ver as horas."

    play sound "audio/sfx/sfx_notificacao.mp3"
    # TODO asset: confirmar se sfx_notificacao.mp3 existe; caso não, usar
    # sfx_telefone_akihiko.mp3 como placeholder.

    "Uma notificação apareceu na tela."

    "Ele abre. É uma mensagem automática do próprio aplicativo de mensagens."

    stop sound fadeout 1.0

    "Não. Ninguém enviou nenhuma mensagem para ele."

    "Miyagi para de ler o livro e olha para ele."

    m "Como você planeja passar o dia?"

    k "O que vale a pena fazer a esta altura?"

    m "… Não há nada que você queira fazer hoje?"

    k "Eu realmente queria fazer muitas coisas ainda, mas eu não sei por onde começar."

    m "Talvez seja um bom momento para mais um teste. Esse será diferente das perguntas que fiz anteriormente."

    m "Quero que você me diga as palavras que vêm à sua cabeça que melhor expressam como você está se sentindo agora."

    m "Não pense muito sobre isso, apenas responda de forma honesta. Peço que feche os seus olhos."

    "Kusunoki fecha os olhos."

    nvl clear


    # ------------------------------------------------------------------
    # 3. TESTE DE SELEÇÃO DE PALAVRAS
    # ------------------------------------------------------------------

    label cap2_teste:

    $ set_hora("AM 11:20")

    scene black with fade

    "O HUD escurece. Palavras começam a aparecer, uma após a outra."

    "Ele escolhe aquelas que melhor representam o que sente agora."

    # TODO sistema: chamar a tela de seleção de palavras (tela_teste.rpy),
    # com 12 palavras por sessão sorteadas de um pool maior.
    # O GDD diz "12 palavras em 20 sessões" — confirmar a redação com o time.
    # Exemplo:
    # call selecao_palavras from _call_selecao_palavras_cap2

    scene black

    "O teste termina."

    m "O teste acabou. Pode abrir os olhos."

    scene scene_background
    show bg apartamento at background_in_frame with dissolve
    $ set_hora("AM 11:40")

    # TODO sistema: exibir o laudo "Preso ao Pessimismo" via tela_laudo.rpy
    # Texto do laudo (referência para o módulo de sistemas):
    #
    # "Preso ao Pessimismo"
    # Você não é muito sensível à negatividade?
    # Deve estar bastante deprimido neste momento e se sentindo uma verdadeira vítima.
    # Além disso, você reluta em confrontar o passado. Não é o presente que deseja
    # rejeitar, mas aquilo que já aconteceu: uma realidade que não pode ser desfeita.
    # No seu caso, talvez seja melhor simplesmente aceitar o que aconteceu, sem
    # enxergar os acontecimentos sob uma perspectiva totalmente positiva ou negativa.
    #
    # call mostrar_laudo_palavras from _call_mostrar_laudo_palavras_cap2

    "Miyagi devolve um papel com o resultado do teste."

    nvl clear


    # ------------------------------------------------------------------
    # 4. A MENSAGEM DE AKIHIKO E A CAMINHADA
    # ------------------------------------------------------------------

    label cap2_caminhada:

    "Eles conversam um pouco sobre como passar os próximos dias."

    play sound "audio/sfx/sfx_notificacao.mp3"

    "Até que o celular de Kusunoki vibra."

    stop sound fadeout 1.0

    "É uma mensagem de Akihiko."

    a "Kusunoki? Cara, faz quanto tempo. Desculpa não ter respondido antes, tava enrolado com o trabalho."

    a "Podemos marcar sim. Que tal amanhã à tarde, numa cafeteria? Conheço um lugar tranquilo."

    k "…ele respondeu."

    m "Parece surpreso."

    k "Eu já tinha assumido que ele não ia responder. Que talvez nem lembrasse de mim."

    m "Ele lembrou."

    "Kusunoki digita uma resposta curta confirmando o encontro."

    k "Amanhã, então."

    nvl clear

    scene scene_background
    show bg rua_vazia at background_in_frame with fade
    $ set_hora("PM 02:30")
    $ set_dias(79)

    play ambiente "audio/sfx/amb_noite_cidade.mp3" fadein 2.0

    "No dia seguinte, Kusunoki e Miyagi caminham juntos até a cafeteria."

    k "A pessoa que vou me encontrar hoje se chama Akihiko… ele era meu amigo do ensino médio."

    k "Ele também era muito inteligente e tirava notas impressionantes. A diferença era que ele tinha muitos amigos e conseguia conversar com as pessoas com extrema facilidade, ao contrário de mim."

    k "Apesar de não parecer, ele foi um dos amigos que eu mais consegui conversar… e um dos melhores que eu tive."

    k "Então eu queria poder ter uma conversa despreocupada com ele de novo, como era antes."

    m "Eu entendo."

    stop ambiente fadeout 1.5

    nvl clear

    "Para dizer a verdade, eu tenho outro objetivo também."
    "Eu queria que o relacionamento entre mim e Miyagi, como observadora, fosse interpretado por Akihiko como minha namorada."
    "Sei que isso é patético, mas eu queria que ele pensasse isso."

    nvl clear


    # ------------------------------------------------------------------
    # 5. A CAFETERIA
    # ------------------------------------------------------------------

    label cap2_cafeteria:

    scene scene_background
    show bg entardecer at background_in_frame with fade
    # TODO asset: substituir por um bg de interior de cafeteria
    $ set_hora("PM 03:00")

    play music "audio/music/by_your_side.mp3" fadein 2.0

    "Kusunoki chega trinta minutos mais cedo."

    "Ele escolhe uma mesa perto da janela e se senta."

    "A atendente se aproxima."

    aten "Boa tarde. Você gostaria de alguma coisa?"

    k "Sim, eu queria um café, por favor. E você, Miyagi, vai querer algo?"

    m "… Você deve se abster de falar comigo em público."

    k "… O que? Qual é o problema?"

    m "Acredito que tenha explicado a você no começo, mas… a presença de nós, observadores, não pode ser notada por ninguém a não ser aqueles que são observados e pelos funcionários da empresa."

    "Miyagi acena com a mão na frente do rosto da atendente. A atendente não reage."

    m "Assim… qualquer ação que faço a uma pessoa é tratada como se nem tivesse acontecido."

    m "A questão é que… parece que você está falando sozinho para os outros, Kusunoki."

    "A atendente começa a olhar com desconforto para Kusunoki."

    aten "Só um segundo… eu já volto com o seu café."

    "Ela se afasta rapidamente."

    nvl clear

    "Kusunoki espera por dez minutos."

    "Começa a repensar se foi uma boa ideia."

    "Talvez eu não me reencontre com Akihiko afinal. É melhor eu ir embora."

    nvl clear

    play music "audio/music/see_you_tomorrow.mp3" fadein 2.0

    a "Dae, Kusunoki! Tudo certo? Há quanto tempo."

    k "Pois é, já faz um tempo."

    a "Você escolheu bem o lugar. Eu já fui aqui antes com alguns amigos uma vez. Você já veio aqui alguma vez?"

    k "Não, é a primeira vez que eu venho aqui."

    a "Aqui tem alguns tipos de bolo muito bons. Vou pedir algum para você provar. Mas como anda a vida? Você está na faculdade agora?"

    "Eles conversam por longos quarenta minutos."

    "É uma conversa tão agradável que Kusunoki, por um momento, esquece que vendeu sua expectativa de vida."

    nvl clear

    a "A propósito, Kusunoki, você ainda desenha?"

    k "Não, eu gostava bastante de desenhar."

    k "Quando eu estava no ensino médio, eu comecei a estudar perspectiva, anatomia, luz e sombra, pontos de fuga e até outros traços e estilos de desenho."

    k "Eu tentei desenhar todos os dias para melhorar no desenho. Lembro que eu comprei até um sketchbook e consegui completar metade das páginas, mas acabei parando de desenhar com o tempo, principalmente quando entrei na faculdade."

    a "Ah, é mesmo?… foi o que eu pensei. Você tirava notas tão altas em exatas. Acho que não combina muito com você."

    a "Se você ainda desenhasse eu não sei o que teria feito."

    "Essa única frase põe fim em toda a felicidade que Kusunoki sentia até o momento."

    nvl clear

    "Ei, Akihiko, essa era a única coisa que você não poderia ter dito."
    "É verdade, eu desisti, mas isso não significa que seja legal comentar sobre isso."

    nvl clear

    m "Parece que você não gostou muito do comentário do seu amigo."

    k "Não foi nada. Ele só não pensou muito antes de falar."

    m "Na verdade, talvez Akihiko não seja tão próximo de você quanto você imagina."

    m "No curso original de sua vida, vocês iriam deixar de ser amigos em dois anos por uma discussão fútil sobre um assunto sem importância."

    m "Em poucos meses, você mesmo iria concluir que, se fosse para vocês terem acabado a amizade daquele jeito, seria melhor vocês nunca terem se conhecido."

    m "Você deveria terminar logo antes que chegue a esse ponto. Nada de bom virá em estender algo que já deveria ter acabado, Kusunoki."

    nvl clear


    # ------------------------------------------------------------------
    # 6. O COPO
    # ------------------------------------------------------------------

    label cap2_copo:

    "Nesse momento, Kusunoki explode."

    "Ele fica tão profundamente irritado com todas as circunstâncias de sua vida que pega um copo de vidro em cima da mesa e o joga na parede."

    stop music

    play sound "audio/sfx/sfx_vidro_quebrando.mp3"
    # TODO asset: confirmar se sfx_vidro_quebrando.mp3 existe; caso não,
    # adicionar ao pacote de SFX.

    scene black with vpunch

    "O som do vidro quebrando ecoa pela cafeteria."

    "O HUD fica completamente escuro. Silêncio."

    pause 3.0

    "Akihiko fica confuso."

    "Miyagi fica triste ao ver a reação dele."

    "Kusunoki se levanta e vai embora, sem dizer nada."

    stop sound fadeout 1.0

    nvl clear


    # ------------------------------------------------------------------
    # 7. A CAMINHADA DE VOLTA
    # ------------------------------------------------------------------

    label cap2_retorno:

    scene scene_background
    show bg rua_vazia at background_in_frame with fade
    $ set_hora("PM 04:30")

    "Ele caminha rapidamente de volta para o apartamento."

    "Enquanto caminha, pensa consigo mesmo:"

    "Enquanto Akihiko mudou… eu continuei o mesmo. Talvez ele estivesse certo no fim das contas."

    nvl clear

    "Miyagi o acompanha, caminhando atrás dele."

    k "Miyagi, sinto muito pelo que fiz lá atrás. Você se machucou?"

    m "Não."

    k "Olha, me desculpa…"

    m "Está tudo bem, porque o copo não me atingiu de fato."

    k "Deve ser um trabalho desagradável ter que lidar com lixo como eu o tempo todo."

    m "Sua compreensão é apreciável."

    k "Você já teve que lidar com pessoas como eu antes, não foi? Caras que perdem a cabeça quando estão prestes a morrer e descarregam sua raiva em seus observadores."

    m "Na verdade, você é um caso mais fácil. Já houve muitos outros que fizeram coisas muito piores."

    k "Por que você aceitou esse trabalho?"

    m "Porque eu preciso fazer. É isso."

    nvl clear

    "Acho que não é só isso, mas não vou insistir. Não vale a pena."
    "Ela parece que não gostou muito da pergunta…"
    "Se fosse qualquer outra garota eu pediria desculpas na hora, mas já que é Miyagi…"

    nvl clear

    m "Kusunoki, posso te perguntar uma coisa?"

    k "Ah… sim. O quê?"

    m "Pelo pouco que sei a seu respeito, você parece ter medo de perder as pessoas que você estima, mas… quem tem medo de perder você?"

    "Kusunoki nem consegue formular uma resposta."

    m "Eu posso me enganar no que vou dizer, mas… as pessoas que uma vez tentaram se aproximar de você, nunca mais irão fazer isso de novo, porque você enxerga as pessoas apenas como um meio de preencher a sua própria solidão, e ironicamente, todas elas parecem saber disso."

    k "… Como você pode ter tanta certeza disso?"

    m "De fato, não tenho certeza sobre isso, porém… por que você quis se reencontrar com Akihiko, afinal?"

    nvl clear


    # ------------------------------------------------------------------
    # 8. A ESCOLHA — POR QUE REENCONTRAR AKIHIKO?
    # ------------------------------------------------------------------

    label cap2_motivo:

    menu:

        "Porque eu queria que as coisas fossem como eram antes":
            $ akihiko_motivo = "antes"

            k "Porque eu queria que as coisas fossem como eram antes."

            m "Antes de quê?"

            k "Antes de eu precisar pensar tanto para conversar com alguém. Antes de cada encontro parecer… uma avaliação."

            k "Quando eu estava no ensino médio, conversar com Akihiko era muito mais simples. Eu não precisava ficar pensando no que deveria dizer ou em como deveria agir."

            m "Então você não queria reencontrar Akihiko. Queria recuperar o que sentia quando estava com ele."

            k "…"

            m "Mas você se encontrou com a pessoa que ele é agora, não com a lembrança que guardou dele."

            k "Eu sei. É só que… eu não esperava que as coisas tivessem mudado tanto."

            m "Você esperava que, depois de todos esses anos, pudesse simplesmente retomar a relação de onde havia parado?"

            k "Não é isso. Mas, por alguns minutos, parecia que nada tinha mudado."

            m "Até que ele disse algo que não correspondia à lembrança que você queria preservar."

            k "Não foi isso. Aquilo ainda era importante para mim."

            m "Então você ficou magoado porque algo que ainda possui importância para você pareceu insignificante para outra pessoa."

            k "... É. Acho que foi isso."

            m "Você poderia ter dito a ele."

            k "Falar isso agora é fácil…"

            m "Mas, em vez disso, decidiu que aquela conversa inteira havia perdido o valor."

            k "Não foi bem assim..."

            m "Talvez você não quisesse se reencontrar com Akihiko afinal, apenas sentir novamente uma parte do seu passado que já não existe mais."

            "Kusunoki permanece em silêncio."

        "Porque ele é um dos únicos amigos que eu tenho":
            $ akihiko_motivo = "amigo"

            k "Porque ele é um dos únicos amigos que eu tenho."

            m "Você ainda o considera seu amigo?"

            k "Eu… não sei."

            m "Então talvez estivesse tentando descobrir se ainda havia alguém a quem pudesse chamar de amigo."

            k "Isso é tão ruim assim?"

            m "Não. Porém, parece que você colocou sobre esse encontro a responsabilidade de provar que ainda não está sozinho."

            k "…"

            m "Talvez não tenha percebido. Mas, quando ele disse algo que o magoou, você reagiu como se estivesse perdendo muito mais do que uma conversa desagradável."

            k "Eu só não queria que as coisas fossem assim… Eu só não queria que ele dissesse aquilo."

            m "E, no entanto, foi você quem decidiu encerrar o encontro."

            k "… Parece que cada pessoa que eu conheço está fadada a sair da minha vida da pior maneira possível… e isso sempre com as que eu mais me esforcei para impedir que isso aconteça…"

            m "Entendo."

            k "E agora eu consegui estragar tudo… de novo."

            m "Você ainda pode ter outras oportunidades de conversar com pessoas. Mas precisa compreender que elas não existem apenas para preencher os espaços vazios da sua vida."

            "Kusunoki abaixa a cabeça."

        "Porque ele foi muito importante para mim":
            $ akihiko_motivo = "importante"

            k "Porque ele foi muito importante para mim."

            m "O que o tornou tão importante?"

            k "Ele conversava comigo como se fosse algo natural. Não ficava tentando descobrir o que havia de errado comigo, nem parecia se incomodar quando eu ficava em silêncio. Eu podia simplesmente ser eu mesmo."

            m "Você não precisava se preocupar com a maneira como ele o enxergava?"

            k "Não tanto quanto com as outras pessoas. Acho que ele foi uma das poucas pessoas com quem eu realmente podia contar os meus problemas… sem ser julgado."

            m "E você queria reencontrá-lo por causa disso?"

            k "Sim. Acho que queria saber se ainda existia alguma coisa daquela época. Se ele ainda se lembrava de mim da mesma maneira."

            m "Você queria agradecer por isso?"

            k "Talvez. Não sei se conseguiria dizer essas coisas diretamente a ele, mas... acho que gostaria que ele soubesse que nossa amizade foi importante para mim."

            m "Você chegou a dizer alguma coisa?"

            k "Não."

            m "Por quê?"

            k "… Talvez porque parecesse estranho depois de tanto tempo. Ou porque eu tivesse medo de que ele não sentisse o mesmo."

            m "Entendo."

            k "É estranho, não é? Alguém pode fazer parte de um período tão importante da sua vida e, depois de alguns anos, vocês mal conseguem se cumprimentar."

            m "O fato de uma relação ter mudado não implica que tudo o que ela representou tenha perdido o valor."

            k "..."

            m "Talvez você não tenha conseguido dizer a ele o quanto aquela amizade significou para você. Mas isso não torna o passado menos importante."

            "Kusunoki permanece em silêncio por alguns instantes."

    nvl clear


    # ------------------------------------------------------------------
    # 9. CONVERGÊNCIA — A CONVERSA CONTINUA
    # ------------------------------------------------------------------

    label cap2_convergencia:

    scene scene_background
    show bg rua_vazia at background_in_frame with dissolve
    $ set_hora("PM 05:00")

    m "Você disse que queria ter uma conversa despreocupada com ele. Mas, durante boa parte do encontro, parecia preocupado com a maneira como ele o enxergava."

    k "E qual é o problema?"

    m "… Você parece fazer disso uma condição para conseguir permanecer perto de alguém."

    k "Você está dizendo que sou egoísta?"

    m "Estou dizendo que talvez esteja tão preocupado com o que as pessoas representam, ou pensam sobre você, que acabe deixando de perceber quem elas realmente são."

    k "..."

    m "Isso não significa que você não goste de Akihiko. É possível estimar alguém de verdade e, ao mesmo tempo, procurar nessa pessoa uma resposta para a própria solidão."

    k "Acho que... eu só queria que ele ainda gostasse de mim. Como antes."

    m "E, quando não teve certeza disso, você quebrou o copo e foi embora."

    k "… Eu não quis fazer isso."

    m "Mas você poderia apenas ter continuado a conversa e ignorado aquilo."

    k "Falar é fácil…"

    m "Entendo. Não posso afirmar que compreendo completamente o que você sente."

    "Uma breve pausa."

    m "Mas há outra coisa que gostaria de perguntar."

    k "O quê?"

    m "Antes de Akihiko chegar, você estava pensando em como gostaria que ele interpretasse a minha presença, não estava?"

    k "..."

    m "Você queria que ele pensasse que eu era sua namorada."

    k "… … … Sim…"

    m "Não é difícil perceber que você estava preocupado com a impressão que causaria."

    k "Não era exatamente isso..."

    m "Então o que era?"

    k "Eu só queria que ele pensasse que eu tinha conseguido... ser como as outras pessoas. Alguém que tem amigos. Alguém que consegue manter um relacionamento. Alguém que tem uma vida normal."

    "Miyagi permanece em silêncio por alguns instantes."

    m "Você queria que Akihiko enxergasse em você alguém que talvez nem você mesmo acredite ser."

    k "..."

    "Kusunoki olha para o chão enquanto continua caminhando."

    k "Eu realmente não queria que tudo terminasse desse jeito. E… não queria que você tivesse que presenciar aquilo também. Deve ser desagradável ter que lidar com lixo como eu o tempo todo."

    m "Já lhe disse que existem casos piores."

    k "Mesmo assim..."

    m "Você não precisa se desculpar repetidamente. Apenas precisa compreender por que agiu daquela maneira e evitar repetir o mesmo comportamento."

    "Kusunoki solta um pequeno suspiro."

    k "Não é fácil conviver com você…"

    "Ele olha brevemente para Miyagi. Embora sua expressão continue praticamente inalterada, ela parece um pouco menos distante do que antes."

    k "Posso perguntar uma coisa?"

    m "Pode."

    k "Você acha difícil conviver comigo?"

    m "Com certeza."

    "Miyagi nem ao menos hesitou em responder."

    k "... Você poderia ter pensado um pouco antes de responder."

    m "Você pediu uma resposta honesta."

    k "..."

    "Os dois continuam caminhando."

    m "Mas não considero que você seja uma pessoa impossível de conviver."

    "Kusunoki olha novamente para ela."

    k "Isso é um elogio?"

    m "Não particularmente."

    k "Entendi..."

    "Uma breve pausa se estabelece entre os dois."

    nvl clear

    "Provavelmente não."

    "Mas, pelo menos, eu vou tentar fazê-la se lembrar de mim como uma pessoa mais fácil de se conviver."
    
    nvl clear


    # ------------------------------------------------------------------
    # 10. TRANSIÇÃO PARA O CAPÍTULO 3
    # ------------------------------------------------------------------

    label cap2_transicao:

    scene scene_background
    show bg entardecer at background_in_frame with fade
    $ set_hora("PM 06:00")
    $ set_dias(60)

    play music "audio/music/lost_library.mp3" fadein 2.0

    "Algumas semanas se passam."

    "O tempo continua a diminuir, silencioso e implacável."

    "E, aos poucos, outro nome começa a ocupar os pensamentos de Kusunoki."

    "O nome que ele não consegue pronunciar em voz alta."

    k "Miyagi."

    m "Sim?"

    k "Ainda faltam sessenta dias."

    m "Sim."

    k "E eu ainda não fui ver Himeno."

    "Miyagi fecha a agenda e olha para ele com atenção."

    m "O senhor pretende ir?"

    "Kusunoki não responde imediatamente. Ele olha para o horizonte, onde o sol começa a se pôr."

    k "…eu acho que preciso."

    nvl clear

    stop music fadeout 2.0

    scene black with fade

    "Fim do Capítulo 2."

    return