# Capítulo 1 - Kusunoki (Dias restantes: 90 → 80)

label cap1_kusunoki:

    call screen tela_capitulo(1, "Kusunoki")

    # 1. MEMÓRIAS
    play music "audio/music/OST_04 - CAPÍTULO I - MEMÓRIA COM HIMENO.MP3" fadein 2.0
    $ set_hora("PM 06:40")
    scene black with fade

    "Kusunoki leva essa frase em consideração. Em profunda consideração."

    "Quando era criança, ele era o melhor aluno da sala, com as maiores notas, frequentemente tirando notas máximas sem muito esforço."

    "Sua constância em manter médias altas era algo comum e o fez pensar que era especial. Achava que seria famoso e rico um dia."

    "Quando eu era criança, eu sempre fui um dos melhores alunos da sala."
    "E sempre tive facilidade em tirar notas altas."
    "Então pensei que cresceria e seria rico ou reconhecido um dia."

    nvl clear

    "Eu olhava para as outras crianças da sala e não tinha habilidade nem humildade para esconder isso."
    "Isso, naturalmente, fez com que meus colegas não gostassem de mim."

    nvl clear

    "Eu sempre tive médias altas, mas não era o único que conseguia isso."
    "Sim… Himeno."
    "Por causa dela, nenhum de nós dois conseguia ser o primeiro da turma."

    nvl clear

    "De algum jeito, ela era a única pessoa com quem eu conseguia conversar."
    "Nossas casas eram bem próximas, nossos pais eram amigos, estudávamos na mesma sala."
    "Nos conhecíamos desde a infância."

    nvl clear

    "Kusunoki também se lembra de uma promessa que os dois fizeram quando tinham 10 anos."

    scene scene_background
    show bg festival_lanternas at background_in_frame with fade

    "Em um festival escolar, próximo do fim do ano, ele e Himeno estavam sentados em um lugar mais reservado."

    scene scene_background
    show bg memoria_himeno at background_in_frame with fade

    "Himeno disse que, quando ambos tivessem 20 anos e se tornassem ricos, famosos ou reconhecidos, caso nenhum dos dois tivesse se casado até lá, eles deveriam se encontrar e se casar."

    h "Nós dois somos os melhores alunos da sala. Ninguém da nossa turma, nem das outras salas, tem as maiores notas como nós."

    k "Eu já sei disso."

    h "Não é só isso. Se continuarmos assim, vamos entrar em qualquer universidade do Japão, vamos ter futuros brilhantes."

    h "Kusunoki, daqui a 10 anos, quando nós tivermos 20 anos e formos ricos e famosos… caso nenhum de nós se case até lá, nós devemos nos casar."

    "..."

    k "O quê? Isso é sério?"

    "Himeno começa a rir, com um pouco de nervosismo e vergonha."

    h "É só uma piada…"

    "Era apenas uma promessa entre duas crianças. Mas Kusunoki a manteve por 10 anos."


    # 2. A NOITE DO DINHEIRO
    label cap1_noite:

    scene scene_background
    show bg cidade_noite at background_in_frame with fade

    $ set_hora("PM 06:40")

    "No começo da noite, Kusunoki sai do prédio com o dinheiro em mãos, dentro de um envelope."

    "No fim, eu vendi toda minha expectativa de vida, ficando apenas com três meses."

    nvl clear

    scene scene_background
    show bg mercado at background_in_frame with fade
    $ set_hora("PM 07:20")

    "Kusunoki vai até um mercado."

    "Em sua primeira compra com o dinheiro, ele gasta com latas de sake barato e bebida alcoólica de qualidade mediana."

    $ gastar(2800)

    scene scene_background
    show bg rua_vazia at background_in_frame with fade

    "Caminhando de volta para o apartamento, ele se questiona sobre o porquê de estar bebendo."

    "Começa a ficar triste com isso. Então decide se afogar ainda mais em bebida para, ironicamente, esquecer que está bebendo."

    "Por que eu estou bebendo?"
    "Estou comemorando ou afogando minha tristeza?"

    nvl clear

    "Kusunoki começa a beber ainda mais para esquecer que está bebendo."


    # 3. MIYAGI CHEGA
    label cap1_miyagi:

    scene scene_background
    show bg apartamento at background_in_frame with fade
    $ set_hora("AM 09:11")

    "No dia seguinte, Kusunoki acorda com a pior ressaca de sua vida ao ouvir alguém batendo na porta."

    play music "audio/music/OST_05 - CAPÍTULO I - MIYAGI APARECE.MP3" fadein 2.0

    "Era a jovem que o atendeu ontem."

    k "Você foi a atendente que me atendeu ontem?"

    m "Sim, você está certo. A partir de hoje, serei sua observadora."

    k "... oi?"

    m "Caso não tenha explicado ontem: é protocolo da empresa. Quando a expectativa de vida de alguém é inferior a um ano, outra pessoa precisa observá-lo nesse intervalo."

    m "Veja bem, muitos que chegam a esse intervalo começam a se desesperar e acabam causando problemas."

    m "Para evitar isso, a empresa adotou o sistema de observadores."

    k "E o que aconteceria se eu causasse algum problema?"

    m "O observador entraria em contato com a empresa imediatamente, e a vida do indivíduo se encerraria no mesmo instante."

    "Algum tempo se passa, e o silêncio toma conta do apartamento."

    "Ele não consegue dormir, nem agir normalmente sob a presença e a observação de uma jovem que não conhece."

    m "Está tudo bem você fingir que não estou aqui e se comportar normalmente."

    m "Se você não causar problemas por tempo suficiente, não haverá necessidade de observadores e irei encerrar minha observação."

    m "Então, por favor, se controle até que isso ocorra."

    k "Qual é o seu nome?"

    m "Miyagi."


    # 4. TESTE PSICOLÓGICO
    label cap1_teste:

    $ set_hora("AM 09:40")

    m "Talvez, para entender melhor como você pensa, você deva responder dez perguntas sobre si mesmo."

    m "É um protocolo da empresa. Ajuda o indivíduo a se conhecer e a fazer escolhas melhores, baseadas em como ele se comporta diante dos outros."

    m "Não pense demais. Apenas responda com honestidade."

    "Kusunoki fica relutante, mas aceita responder."

    "Miyagi começa a perguntar, anotando tudo em uma agenda."

    call teste_psicologico from _call_teste_psicologico

    "Miyagi devolve um papel com um texto, para ajudar Kusunoki a se conhecer melhor."

    call mostrar_laudo from _call_mostrar_laudo

    m "Farei mais testes eventualmente."

    m "Esclareceu algo em você?"

    k "Tá… mas esse resultado não foi muito preciso."

    k "Ele não é coerente com quem eu realmente sou."

    m "O resultado não foi coerente com quem você é… ou com quem você sempre foi?"

    "Silêncio brutal. Por longos segundos, para Kusunoki, pareceram horas."

    k "Isso é uma pergunta filosófica ou você está tentando me ajudar de alguma forma?"

    m "Meu papel como observadora é justamente ajudá-lo a fazer escolhas prudentes no pouco tempo que você possui."


    # 5. A LISTA DE DESEJOS E A DISCUSSÃO
    label cap1_lista:

    $ set_hora("AM 11:00")

    "Realmente… ter passado a noite inteira bebendo foi o pior jeito de começar meus últimos três meses."

    nvl clear

    k "Preciso fazer algo…"

    "Ele pega um caderno e uma caneta e começa a fazer uma lista de coisas que quer fazer."

    "No início, ele escreve coisas superficiais. Mas, à medida que escreve, seus desejos ficam mais pessoais."

    "Não ir mais para a faculdade."
    "Não trabalhar."
    "Ver lugares bonitos."

    nvl clear

    "Conversar com Akihiko."
    "Se encontrar com Himeno."

    nvl clear

    m "Sugiro que não faça isso."

    stop music

    k "Os observadores agora têm o dever de se intrometer nas questões pessoais das outras pessoas?"

    m "A senhorita Himeno mal se lembra de você… e claro, isso inclui a promessa que vocês fizeram com 10 anos."

    "Kusunoki fica estático. Responde com um pouco de hesitação."

    k "Como você sabe o que aconteceu há 10 anos?"

    m "Não… senhor Kusunoki. De fato, conheço previamente os principais episódios do seu passado."

    m "Entretanto, tudo que sei sobre a sua vida futura se baseia em probabilidades prováveis do que aconteceria."

    m "É claro que, agora, são apenas informações sem importância, já que você mudou seu futuro drasticamente ao vender sua expectativa de vida."

    m "A senhorita Himeno parece ser uma pessoa muito importante para você. O resumo da sua vida transbordava sobre ela."

    "Kusunoki começa a ficar incomodado."

    k "Então todo o resto não teve importância? É isso que você quis dizer?"

    "Miyagi responde com muita neutralidade e paciência."

    m "É possível… Se você deseja minha opinião sincera, se reencontrar com a senhorita Himeno seria uma perda de tempo."

    m "Isso apenas estragaria a sua memória sobre ela."

    k "Minha memória já está estragada há muito tempo…"

    k "E talvez você esteja dizendo isso porque está tentando me proteger e me ajudar… Mas talvez eu não quisesse ouvir isso de você."

    k "Talvez eu quisesse ouvir isso diretamente da boca da Himeno."

    k "Não quero que você continue interferindo na minha vida."

    m "Peço desculpas."

    "Miyagi se distancia de Kusunoki."

    m "Respeito a sua liberdade de se machucar e se desesperar, e vou me abster de interferir em qualquer outro item da sua lista."

    m "Faça o que quiser, contanto que não cause problemas aos outros… Não vou impedir."

    "Era isso que eu faria de qualquer jeito."

    nvl clear

    "Ele percebe, sutilmente, que a expressão de Miyagi não estava mais neutra como antes. Parecia um pouco triste."

    "Ele sente um pouco de culpa, mas logo ignora."


    # 6. A LIGAÇÃO PARA AKIHIKO (primeira escolha)
    label cap1_ligacao:

    play music "audio/music/OST_06 - CAPÍTULO I - MENSAGEM PARA AKIHIKO.MP3" fadein 2.0

    scene scene_background
    show bg frente_apartamento at background_in_frame with fade
    $ set_hora("PM 08:31")

    "Kusunoki sai do apartamento e desce até a entrada do prédio."

    k "Eu já volto. Só vou ligar para alguém."

    "Miyagi se levanta e o segue sem dizer nada."

    "Kusunoki pega o telefone e liga para um amigo do ensino médio, Akihiko."

    "Eles eram muito próximos, ambos muito inteligentes. Conversavam diariamente e se ajudavam com trabalhos e projetos do colégio."

    "Kusunoki tinha muita consideração por ele. Porém, no último ano do colégio, Akihiko passou a fazer novos amigos e a querer se enturmar. Kusunoki nunca teve facilidade nem interesse em socializar com desconhecidos."

    "Aos poucos, a amizade esfriou. Eles pararam de conversar depois que terminaram o ensino médio."

    "Agora, com apenas três meses de vida, ele se vê ligando para Akihiko."

    play sound "audio/sfx/sfx_telefone_akihiko.mp3"

    pause 5.0

    stop sound fadeout 1.0

    "Ninguém atende. Parece que ele não pode atender agora."

    "Depois de um silêncio triste, Miyagi fala com um pouco de pena."

    m "Seu amigo que você acabou de tentar ligar… era seu último raio de esperança."

    m "O senhor Akihiko era uma das únicas pessoas que você pensou que ainda tinha consideração por você."

    "Kusunoki não tenta revidar nem responder. Ele apenas desliga o celular, respira fundo e pensa…"

    menu:

        "Ela está certa…":
            $ escolha_ligacao = "certa"

            "Ela está certa… talvez seja melhor eu apenas enviar uma mensagem para ele, em vez de ligar."
            "Ele poderá ver quando puder ou tiver tempo…"

        "Ela está errada…":
            $ escolha_ligacao = "errada"

            "Ela está errada… ela não me conhece de verdade e, mesmo se conhecesse, não deveria dizer algo assim…"
            "Mas… há algo verdadeiro no que ela diz."
            "Eu preciso fazer alguma coisa."

    nvl clear

    "Ele religa o celular e escreve uma mensagem de texto, escolhendo cuidadosamente cada uma de suas palavras."

    "Ele envia a mensagem, perguntando se os dois poderiam se reencontrar novamente."


    # 7. O JANTAR E A CONVERSA HONESTA
    label cap1_jantar:

    scene scene_background
    show bg apartamento at background_in_frame with fade
    $ set_hora("PM 09:40")

    "Eles voltam ao apartamento. Kusunoki prepara algo para ambos comerem e, enquanto come, se afoga em sake barato."

    k "O que você está anotando?"

    m "É apenas um diário de observação."

    k "Mas o que especificamente você escreve?"

    m "Escrevo um relatório sobre seu estado psicológico, além dos acontecimentos principais que ocorrem ao longo dos seus últimos meses."

    "Kusunoki começa um monólogo sobre o próprio estado."

    k "Com meus três meses restantes, com meus 300 mil ienes, eu vou mudar."

    k "Eu sei que eles erraram o valor. É muito baixo para qualquer padrão. Eu vou fazer com que cada um dos que estimaram minha expectativa de vida desse jeito se arrependa do erro que cometeram. Eu vou dar a volta por cima e me vingar desse mundo injusto."

    "Kusunoki começa a beber sua terceira lata de sake."

    m "É o que todos dizem."

    m "Apesar de ser uma pessoa sem esperança antes, agora que você percebeu seus erros, você acha que conseguirá fazer alguma coisa… Isso é um erro de julgamento crítico."

    "Por um instante, Kusunoki perde a anestesia que a bebida lhe trazia e, em um raio de lucidez, decide prestar atenção ao que Miyagi diz."

    m "Senhor Kusunoki, a razão pela qual sua expectativa de vida foi avaliada em ¥300.000 é porque você, na rota original de sua vida, em 30 anos… não realizou nada."

    m "O que um homem que não realizou nada em 30 anos poderá fazer em meros três meses?"

    k "Eu… não vou saber se não tentar."

    m "Três meses são muito pouco para mudar algo significativo. No entanto, também é muito tempo para não fazer nada."

    m "Você não concorda que é mais sensato acumular uma série de pequenas, porém certas alegrias, e reparar o que for possível do seu passado, em vez de tentar mudar tudo o que há de errado em você em uma noite?"

    k "Tá bom… eu entendi o que você quer dizer. O que você diz faz sentido. Eu só…"

    k "… ainda não consigo entender totalmente o quão inútil eu realmente sou."

    k "Você poderia me contar todas as coisas que teriam acontecido nos meus 30 anos que perdi?"

    k "Talvez, se eu ouvisse isso, eu poderia parar de criar uma esperança irracional. Como passei esses 30 anos?"

    "Miyagi fica em silêncio, com o olhar distante, como se pesasse os pontos positivos e negativos de contar o que muito provavelmente aconteceria."

    m "Suponho que, neste momento… talvez seja melhor que você saiba de tudo."

    m "De qualquer modo, tenha em mente que você não precisa se desesperar com nada do que eu disser."

    m "As coisas que eu sei são baseadas em possibilidades prováveis do que de fato aconteceria. Agora, são apenas coisas que nunca poderão realmente acontecer."

    k "Eu sei disso. Vou ser honesto: eu não tenho motivos para me desesperar. Só se eu chegasse ao ponto onde não houvesse mais nada que pudesse ser feito."

    m "Espero que não ocorra."


    # 8. O FUTURO QUE ELE PERDEU (sem música, sem som)
    label cap1_futuro:

    stop music
    stop sound

    m "Primeiramente, seus anos na faculdade iriam se passar em um piscar de olhos."

    m "Você apenas paga contas, joga jogos no computador, estuda para as provas, escuta músicas e dorme."

    m "Você se forma sem aprender nada em particular."

    m "Embora seu bom histórico escolar lhe renda um trabalho decente e com um bom salário, você acaba em um emprego exaustivo, de alta carga horária."

    m "Você praticamente só se desloca entre sua casa e seu trabalho. Seus olhos estão sempre vazios e cansados, e você se sente exausto e moído todos os dias."

    m "Beber se torna a única coisa que você espera."

    m "Antes que você perceba, está se aproximando dos 30 anos completamente na solidão."

    m "Você acaba comprando uma moto nova de potência elevada e começa a andar de moto sem rumo."

    m "Como você sabe, é um hábito perigoso. Em poucos meses, você sofre um acidente de moto."

    m "O único alívio é que ninguém mais se feriu: você foi o único envolvido na colisão."

    m "Seu corpo ficaria muito debilitado, com ferimentos que deixariam cicatrizes profundas."

    m "Você consideraria seriamente desistir, como último recurso."

    m "Mesmo assim, pensando que talvez algo bom aconteça, você seria incapaz de abrir mão desse fio de esperança e continuar vivo."

    m "Essa falsa esperança leva você até os 50 anos, quando você morre sozinho."

    m "Sem ser amado por ninguém, sem ser lembrado por ninguém… lamentando amargamente que as coisas não deveriam ter sido assim."

    "…"

    pause 3.0

    "Kusunoki não consegue dizer uma única palavra."

    menu:

        "Permanecer em silêncio":
            $ reacao_futuro = "silencio"

            k "..."

            pause 5.0

            m "Não se preocupe excessivamente sobre isso."

            m "Você mudou drasticamente o rumo de sua vida ao vender sua expectativa de vida. Além disso, como havia dito, são fortes possibilidades, não a realidade objetiva da sua vida atual."

            k "Mas… por que isso iria acontecer?"

            m "Caso não tenha percebido ainda, suas escolhas têm consequências… consequências das quais nem o tempo poderá cobri-las."

        "Perguntar o porquê o futuro é tão sombrio":
            $ reacao_futuro = "pergunta"

            k "Por que meu futuro é tão sombrio e assustador?"

            m "São apenas fortes possibilidades do que iria ocorrer, então não é necessário se desesperar."

            m "Entretanto, senhor Kusunoki… nosso futuro é decidido diretamente através de nossas escolhas…"

        "Ficar resignado":
            $ reacao_futuro = "resignado"

            k "Antes de mais nada… agora eu estou feliz por ter vendido minha expectativa de vida…"

            k "Que futuro sombrio…"


    # 9. OS FOGOS DE ARTIFÍCIO
    label cap1_fogos:

    scene scene_background
    show bg noite_estrelada at background_in_frame with fade
    $ set_hora("PM 11:10")

    $ renpy.movie_cutscene("movies/fogos_artificio.webm")

    scene scene_background
    show bg fogos_artificio at background_in_frame with fade

    "De repente, alguns fogos de artifício começam a brilhar no céu."

    "Miyagi se levanta e começa a assisti-los, demonstrando interesse por algo pela primeira vez."

    k "Talvez fosse melhor vender toda a minha expectativa de vida de uma vez. E eu quero ficar sozinho, sem ser observado por ninguém."

    m "O senhor ainda tem mais duas transações de vida útil disponíveis."

    "Kusunoki apenas fica em silêncio."

    "Vou manter isso em mente."

    nvl clear

    scene black with fade

    "Alguns dias se passam."


    # 10. A CARTA E A CÁPSULA DO TEMPO
    label cap1_capsula:

    play music "audio/music/OST_07 - CAPÍTULO I - CÁPSULA DO TEMPO.MP3" fadein 2.0

    scene scene_background
    show bg apartamento at background_in_frame with fade
    $ set_hora("PM 02:00")

    "Em outro dia, Kusunoki decide escrever uma carta para alguém."

    "A única pessoa que vem à mente é Himeno. Ele passa uma hora escrevendo poucas linhas, mas desiste por não encontrar as palavras certas."

    "Até que ele se lembra de algo importante."

    "No ensino fundamental, quando tinha 10 anos, a turma de Kusunoki, incluindo Himeno, escreveu cartas para si mesmos lerem no futuro."

    "Mas a cápsula nunca foi desenterrada."

    "Cápsula do tempo… eu me lembro."
    "Na quinta série, nossa turma enterrou uma cápsula do tempo perto da escola."
    "Cada aluno tinha que escrever uma carta para si mesmo, para ler dez anos depois."

    nvl clear

    "Eu não quis participar. Achei uma perda de tempo."
    "Nossa turma nunca desenterrou aquela cápsula. Acho que os professores só se esqueceram disso…"
    "Mas… a Himeno participou. Provavelmente a carta dela ainda está lá."

    nvl clear

    "Kusunoki se levanta do chão do apartamento."

    k "Vamos desenterrar uma cápsula do tempo."

    m "Você realmente pretende entrar furtivamente em uma escola em plena luz do dia?"

    k "Vou esperar anoitecer, mas não sei como passar o tempo até lá."

    m "Talvez você possa visitar alguns lugares do seu passado."

    k "Eu não tenho… um bom passado ou boas lembranças nessa cidade."

    "A conversa se encerra, e o silêncio paira novamente sobre os dois."

    "Miyagi pega um livro para ler. Kusunoki volta a se sentar no chão do apartamento, sem dizer nada."

    stop music fadeout 2.0

    scene scene_background
    show bg escola at background_in_frame with fade
    $ set_hora("PM 09:00")

    play ambiente "audio/sfx/amb_noite_capsula.mp3" fadein 2.0

    "Na noite do mesmo dia, os dois vão até a escola."

    "Kusunoki se lembra do local exato onde a cápsula foi enterrada, em um terreno mais afastado da escola."

    play sound "audio/sfx/sfx_pa_capsula.mp3"

    "Ele começa a cavar."

    pause 4.0

    stop sound fadeout 1.5

    scene scene_background
    show bg capsula_do_tempo at background_in_frame with fade

    "Ao desenterrar e abrir a cápsula, ele vê as cartas de todos os antigos colegas de turma. Algumas estão mais conservadas que outras, mas todas são legíveis."

    "Na cápsula havia também um mapa da sala com os nomes de todos os colegas daquele ano, com setas apontando para o melhor amigo de cada um, como uma teia de amizades da turma."

    show bg mapa_amizade at background_in_frame with fade
    $ renpy.pause(3.0, hard=True)

    "Ironicamente, o único nome isolado na folha é o de Kusunoki. Ninguém o apontou como amigo, nem o mencionou nas cartas."

    hide bg mapa_amizade with fade

    "Não há nenhuma carta com o nome de Himeno, e o nome dela também não aparece na teia de amizades. Se aparecesse, ela o teria colocado como amigo."

    "Além das cartas, havia uma foto de toda a turma daquele ano."

    scene scene_background
    show bg escola at background_in_frame with fade

    "Kusunoki pega a foto, enterra a cápsula novamente e vai embora para pegar o último metrô da noite."


    # 11. O CAMINHO ATÉ O METRÔ
    label cap1_metro:

    play music "audio/music/OST_08 - CAPÍTULO I - METRÔ.MP3" fadein 2.0

    scene scene_background
    show bg cidade_noite at background_in_frame with fade

    play ambiente "audio/sfx/amb_noite_cidade.mp3" fadein 2.0

    "Depois de uma caminhada em silêncio, Miyagi diz calmamente."

    m "Espero que entenda agora… Você não deve se apegar demais ao seu passado como fez agora."

    "Kusunoki sente o impulso de contrariar ou negar a fala dela, mas só consegue pensar…"

    "Ela está certa…"

    nvl clear

    "Ele fica em silêncio, com uma expressão amarga e levemente irritada."

    "Miyagi continua, com tom neutro e cirúrgico."

    m "Você negligenciou todos eles."

    m "Você ao menos enviou uma carta para a senhorita Himeno?"

    m "Depois do ensino médio, você tentou falar com o senhor Akihiko?"

    m "Você tentou conversar e ser amigo de algum colega de sua sala?"

    m "Sinto muito por lembrar, mas… você não acha que se apegar ao passado… e se culpar agora só lhe trará um remorso sem fruto algum de mudança?"

    "Kusunoki fica em completo silêncio, com o rosto fechado, em estado de negação, como se nem ao menos tivesse ouvido."

    pause 3.0

    scene scene_background
    show bg plataforma_metro at background_in_frame with fade
    $ set_hora("PM 10:00")

    "Os dois chegam à plataforma e aguardam o último metrô da noite."

    scene scene_background
    show bg metro at background_in_frame with fade

    stop ambiente fadeout 1.5

    play sound "audio/sfx/sfx_metro_fim_capitulo.mp3"

    "Os dois pegam o último metrô da noite, por volta das 22h. O vagão está vazio, apenas com Kusunoki e Miyagi."

    "Miyagi se senta um pouco mais afastada e começa a ler um livro para passar o tempo."

    "Depois de longos minutos em silêncio, Kusunoki tira do bolso a foto da turma de quando tinha dez anos."

    "Ele olha atentamente para cada colega. Muitos ele nem reconhece. Mas, ao olhar para si mesmo aos 10 anos, consigo…"

    "A vida inteira… eu achei que seria alguém importante."
    "Achei que me tornaria diferente dos outros."

    nvl clear

    "No fim…"
    "não me tornei nada."

    nvl clear

    "A foto começa a ficar manchada com algumas gotas. Kusunoki começa a chorar."

    "Seus olhos lacrimejam em silêncio, sem fazer nenhum barulho. Ele tenta ao máximo não chorar na frente de Miyagi e se recompor rapidamente."

    "Miyagi apenas observa Kusunoki de modo discreto, fingindo que ainda lê seu livro e que não percebeu sua tristeza, sem dizer uma única palavra."


    # 12. FIM DO CAPÍTULO 1
    label cap1_fim:

    stop sound fadeout 2.0

    # O GDD define que o Cap. I termina em 80 dias.
    $ set_dias(80)

    scene black with fade

    $ renpy.movie_cutscene("movies/TRANSIÇÃO CAPÍTULO I.webm")

    scene scene_background

    "Fim do Capítulo 1."

    jump cap2_akihiko