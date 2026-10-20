# Capítulo 1 - Kusunoki (Dias restantes: 11.051 -> 90)
#definir todas as variáveis de background aqui: image bg ...

label cap1_kusunoki:

    $ set_hora("PM 06:40")
    scene black with fade

    "Kusunoki leva essa frase em consideração. Em profunda consideração."

    "Quando era criança, ele era o melhor aluno da sala, com as maiores notas, quase sem esforço."

    "Sua constância em manter médias altas o fez pensar que era especial. Achava que seria famoso e rico um dia."

    pensa "Quando eu era criança, eu sempre fui um dos melhores alunos da sala."
    pensa "E sempre tive facilidade em tirar notas altas."
    pensa "Então pensei que cresceria e seria rico ou reconhecido um dia."

    nvl clear

    pensa "Eu olhava para as outras crianças da sala e não tinha habilidade nem humildade para esconder isso."
    pensa "Naturalmente, meus colegas não gostavam de mim."

    nvl clear

    pensa "Eu sempre tive médias altas, mas não era o único que conseguia isso."
    pensa "Sim… Himeno."
    pensa "Por causa dela, nenhum de nós dois conseguia ser o primeiro da turma."

    nvl clear

    pensa "De algum jeito, ela era a única pessoa com quem eu conseguia conversar."
    pensa "Nossas casas eram bem próximas, nossos pais eram amigos e estudávamos na mesma sala."
    pensa "Nos conhecíamos desde a infância."

    nvl clear

    "Kusunoki também se lembra de uma promessa que os dois fizeram quando tinham 10 anos."

    "Em um festival escolar, perto do fim do ano, ele e Himeno estavam sentados em um lugar mais reservado."

    "Himeno disse que, quando ambos tivessem 20 anos e fossem ricos, famosos ou reconhecidos, caso nenhum dos dois tivesse se casado até lá, eles deveriam se encontrar e se casar."

    "Era apenas uma promessa entre duas crianças. Mas Kusunoki a manteve por 10 anos."

label cap1_noite:

    scene bg rua_vazia with fade

    #A partir daqui o hud completo aparece, com saldo e dia

    $ ganhar(300000)
    $ set_dias("90")
    $ set_hora("PM 06:40")

    "No começo da noite, Kusunoki sai do prédio com o dinheiro em mãos, dentro de um envelope."

    pensa "No fim, eu vendi toda a minha expectativa de vida, ficando apenas com três meses."

    #Mercado
    scene bg mercado with fade
    $ set_hora("PM 07:20")

    "Kusunoki vai até um mercado."

    "Na sua primeira compra com o dinheiro, ele gasta com latas de sake barato e bebida alcoólica de qualidade mediana."

    $ gastar(2800)

    #Volta para casa
    scene bg rua_vazia with fade

    "Caminhando de volta para o apartamento, ele se questiona sobre o porquê de estar bebendo."

    "Começa a ficar triste com isso. Então decide se afogar ainda mais na bebida para, ironicamente, esquecer que está bebendo."

label cap1_miyagi:
    
    scene bg apartamento with fade
    $ set_hora("AM 09:11") 

    "No dia seguinte, Kusunoki acorda com a pior ressaca de sua vida, ao ouvir alguém batendo na porta."

    play music "audio/music/by_your_side.mp3" fadein 2.0

    "Era a jovem que o atendeu ontem."

    k "Não foi você quem avaliou a minha expectativa de vida ontem?"

    m "Você está correto. A partir de hoje, serei a sua observadora."

    m "Caso não tenha explicado ontem: é protocolo da empresa. Quando a expectativa de vida de alguém é inferior a um ano, outra pessoa precisa observá-lo nesse intervalo."

    m "Veja bem, muitos que chegam a esse intervalo começam a se desesperar e acabam causando problemas."

    m "Para evitar isso, a empresa adotou o sistema de observadores."

    k "E o que aconteceria se eu causasse algum problema?"

    m "O observador entraria em contato com a empresa imediatamente, e a vida do indivíduo se encerraria no mesmo instante."

    "Algum tempo se passa, e o silêncio toma conta do apartamento."

    "Ele não consegue dormir, nem agir normalmente sob a observação de uma jovem que não conhece."

    m "Está tudo bem você fingir que não estou aqui e se comportar normalmente."

    m "Se você não causar problemas por tempo suficiente, não haverá necessidade de observadores e irei encerrar minha observação."

    m "Então, por favor, se controle até que isso ocorra."

    k "Qual é o seu nome?"

    m "Miyagi."


label cap1_teste:

    $ set_hora("AM 09:40")

    m "Talvez, para entender melhor como você pensa, você deva responder dez perguntas sobre si mesmo."

    m "É um protocolo da empresa. Ajuda o indivíduo a se conhecer e a fazer escolhas melhores, baseadas em como ele pensa e se comporta diante dos outros."

    m "Não pense demais. Apenas responda com honestidade."

    "Kusunoki fica relutante, mas aceita responder."

    "Miyagi começa a perguntar, anotando tudo em uma agenda."

    # 10 perguntas
    call teste_psicologico

    "Miyagi devolve um papel com um texto, para ajudar Kusunoki a se conhecer melhor."

    call mostrar_laudo

    m "Isso esclareceu as coisas? Farei mais testes eventualmente."

    k "Eu compreendo."


label cap1_lista:

    $ set_hora("AM 11:00")

    "O silêncio completo volta a pairar sobre o apartamento."

    "Kusunoki percebe que passar a noite bebendo foi o pior jeito de começar seus últimos meses."

    "Então ele pega um caderno e uma caneta e decide fazer uma lista de coisas que quer fazer."

    pensa "Não ir mais para a faculdade."
    pensa "Não trabalhar."
    pensa "Ver lugares bonitos."

    nvl clear

    "À medida que escreve, seus desejos ficam mais pessoais."

    pensa "Conversar com Akihiko."
    pensa "Se encontrar com Himeno."

    nvl clear

    "Miyagi lê esse trecho."

    m "Sugiro que não faça isso."

    stop music

    "Kusunoki fica irritado."

    k "Os observadores agora têm o dever de se intrometer nas questões pessoais das outras pessoas?"

    m "A senhorita Himeno mal se lembra de você… e claro, isso inclui a promessa que vocês fizeram com 10 anos."

    "Kusunoki fica estático. Responde com um pouco de hesitação."

    k "Como você sabe o que aconteceu há 10 anos?"

    m "Não… senhor Kusunoki. De fato, conheço previamente os principais episódios do seu passado."

    m "Entretanto, tudo que sei sobre a sua vida futura se baseia em probabilidades do que aconteceria."

    m "É claro que, agora, são apenas informações sem importância, já que você mudou seu futuro drasticamente ao vender sua expectativa de vida."

    m "A senhorita Himeno parece ser uma pessoa muito importante para você. O resumo da sua vida transbordava sobre ela."

    "Kusunoki começa a ficar incomodado."

    k "Então todo o resto não teve importância? É isso que você quis dizer?"

    "Miyagi responde com muita neutralidade e paciência."

    m "É possível… Se você deseja minha opinião sincera, se reencontrar com a senhorita Himeno seria uma perda de tempo."

    m "Isso apenas estragaria a sua memória sobre ela."

    k "Minha memória já está estragada há muito tempo…"

    k "E talvez você esteja dizendo isso para tentar me proteger. Mas talvez eu não quisesse ouvir isso de você."

    k "Talvez eu quisesse ouvir isso diretamente da boca da Himeno."

    k "Não quero que você continue interferindo na minha vida."

    m "Peço desculpas."

    "Miyagi se distancia de Kusunoki."

    m "Respeito a sua liberdade de se machucar e se desesperar, e vou me abster de interferir em qualquer outro item da sua lista."

    m "Faça o que quiser, contanto que não cause problemas aos outros… Não vou impedir."

    pensa "Era isso que eu faria de qualquer jeito."

    nvl clear

    "Mas ele percebe, sutilmente, que a expressão de Miyagi não estava mais neutra como antes. Parecia um pouco triste."

    "Ele sente um pouco de culpa, mas ignora logo depois."


label cap1_ligacao:

    scene bg rua_vazia with fade
    $ set_hora("PM 08:31")

    "Kusunoki sai do apartamento e desce até a entrada do prédio."

    k "Vou ligar para alguém. Você não precisa me seguir."

    "Miyagi o acompanha mesmo assim, sem dizer uma única palavra."

    "Kusunoki pega o telefone e liga para um amigo do ensino médio, Akihiko."

    "Eles eram muito próximos, ambos muito inteligentes. Conversavam diariamente e se ajudavam com trabalhos e projetos do colégio."

    "No último ano, Akihiko passou a fazer novos amigos e a querer se enturmar. Kusunoki nunca teve facilidade nem interesse em socializar com desconhecidos."

    "Aos poucos, a amizade esfriou. Eles pararam de conversar depois do ensino médio."

    "Agora, com apenas três meses de vida, ele se vê ligando para ele."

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

            pensa "Ela está certa… talvez seja melhor eu apenas enviar uma mensagem para ele, em vez de ligar."
            pensa "Ele poderá ver quando puder ou tiver tempo…"

        "Ela está errada…":
            $ escolha_ligacao = "errada"

            pensa "Ela está errada… ela não me conhece de verdade e, mesmo se conhecesse, não deveria dizer algo assim…"
            pensa "Mas… há algo verdadeiro no que ela diz."
            pensa "Eu preciso fazer alguma coisa."

    nvl clear

    "Ele religa o celular e escreve uma mensagem de texto, escolhendo cuidadosamente cada uma de suas palavras."

    "Ele pergunta se os dois poderiam se reencontrar."

label cap1_jantar:

    play music "audio/music/see_you_tomorrow.mp3" fadein 2.0

    scene bg apartamento with fade
    $ set_hora("PM 09:40")

    "Eles voltam ao apartamento. Kusunoki prepara algo para ambos comerem e, enquanto come, se afoga em sake barato."

    k "O que você está escrevendo?"

    m "Apenas um diário de observação. Registro os acontecimentos e relato o estado psicológico do senhor Kusunoki."

    "Kusunoki começa um monólogo sobre o próprio estado."

    k "Com esses três meses restantes, com meus ¥300.000, eu vou mudar."

    k "Eu vou dar a volta por cima e me vingar desse mundo injusto."

    "Depois de alguns segundos de silêncio…"

    m "É o que todos dizem."

    m "Apesar de ser uma pessoa sem esperança antes, agora que você percebeu seus erros, você acha que conseguirá fazer alguma coisa…"

    m "Isso é um erro de julgamento crítico."

    "Por um instante, Kusunoki perde a anestesia que a bebida lhe trazia e, em um raio de lucidez, decide prestar atenção ao que Miyagi diz."

    m "Senhor Kusunoki, a razão pela qual sua expectativa de vida foi avaliada em ¥300.000 é porque você, nesses 30 anos… não realizou nada."

    m "O que um homem que não realizou nada em 30 anos poderá fazer em meros três meses?"

    k "Eu… não vou saber se não tentar."

    m "Três meses são muito pouco para mudar algo significativo. No entanto, também é muito tempo para não fazer nada."

    m "Você não concorda que é mais sensato acumular uma série de pequenas, porém certas, alegrias?"

    k "Tá bom… eu entendi o que você quer dizer. O que você diz faz sentido."

    k "Eu só…"

    k "… ainda não consigo entender totalmente o quão inútil eu realmente sou."

    k "Você poderia me contar todas as coisas que teriam acontecido nos meus 30 anos que perdi?"

    k "Talvez, se eu ouvisse isso, eu poderia parar de criar uma esperança irracional. Como passei esses 30 anos?"

    "Miyagi fica em silêncio, com o olhar distante, como se pesasse os pontos positivos e negativos de contar o que muito provavelmente aconteceria."

    m "Suponho que, neste momento… talvez seja melhor que você saiba de tudo."

    m "De qualquer modo, tenha em mente que você não precisa se desesperar com nada do que eu disser."

    m "As coisas que eu sei são baseadas em possibilidades prováveis do que de fato aconteceria. Agora, são apenas coisas que nunca poderão realmente acontecer."

    k "Eu sei disso. Vou ser honesto: eu não tenho motivos para me desesperar. Só se eu chegasse ao ponto onde não houvesse mais nada que pudesse ser feito."

    m "Espero que não ocorra."


label cap1_futuro:

    stop music
    stop sound

    "Miyagi começa a contar o futuro que Kusunoki perdeu."

    m "Primeiramente, seus anos na faculdade iriam se passar em um piscar de olhos."

    m "Você apenas paga contas, joga no computador, estuda para as provas, escuta músicas e dorme."

    m "Você se forma sem aprender nada em particular."

    m "Embora seu bom histórico escolar lhe renda um trabalho decente e com bom salário, você acaba em um emprego exaustivo, de alta carga horária."

    m "Você praticamente só se desloca entre sua casa e seu trabalho. Seus olhos estão sempre vazios e cansados, e você se sente exausto e moído todos os dias."

    m "Beber se torna a única coisa que você espera."

    m "Antes que você perceba, está se aproximando dos 30 anos completamente na solidão."

    m "Você acaba comprando uma moto nova de alta cilindrada e começa a andar de moto sem rumo."

    m "Como você sabe, é um hábito perigoso. Em poucos meses, você sofre um acidente de moto."

    m "O único alívio é que ninguém mais se feriu: você foi o único envolvido na colisão."

    m "Seu corpo ficaria muito debilitado, com ferimentos que deixariam cicatrizes e marcas profundas."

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

        "Perguntar o porquê o futuro é tão sombrio":
            $ reacao_futuro = "pergunta"

            k "Por que meu futuro é tão sombrio e assustador?"

            m "São apenas fortes possibilidades do que iria ocorrer, então não é necessário se desesperar."

            m "Entretanto, senhor Kusunoki… nosso futuro é decidido diretamente através de nossas escolhas…"

        "Ficar resignado":
            $ reacao_futuro = "resignado"

            k "Antes de mais nada… agora eu estou feliz por ter vendido minha expectativa de vida…"

            k "Que futuro sombrio…"


label cap1_fogos:

    scene bg noite_estrelada with fade
    $ set_hora("PM 11:10")

    $ renpy.movie_cutscene("movies/fogos_artificio.mp4")

    scene bg noite_estrelada

    "De repente, alguns fogos de artifício começam a brilhar no céu."

    "Miyagi se levanta e começa a assisti-los, demonstrando interesse por algo pela primeira vez."

    k "Talvez fosse melhor vender toda a minha expectativa de vida de uma vez."

    k "E eu quero ficar sozinho, sem ser observado por ninguém."

    m "O senhor ainda tem mais duas transações de vida útil disponíveis."

    "Kusunoki apenas fica em silêncio."

    pensa "Vou manter isso em mente."

    nvl clear

    scene black with fade

    "Alguns dias se passam."


label cap1_capsula:

    play music "audio/music/lost_library.mp3" fadein 2.0

    scene bg apartamento with fade
    $ set_hora("PM 02:00")

    "Em outro dia, Kusunoki decide escrever uma carta para alguém."

    "A única pessoa que vem à mente é Himeno. Ele passa uma hora escrevendo poucas linhas, mas desiste por não encontrar as palavras certas."

    "Até que ele se lembra de algo importante."

    "No ensino fundamental, quando tinha 10 anos, a turma de Kusunoki, incluindo Himeno, escreveu cartas para si mesmos lerem no futuro."

    "Mas a cápsula nunca foi desenterrada."

    "Kusunoki se levanta do chão do apartamento."

    k "Vamos desenterrar uma cápsula do tempo."

    m "Você realmente pretende entrar furtivamente em uma escola em plena luz do dia?"

    k "Vou esperar anoitecer, mas não sei como passar o tempo até lá."

    m "Talvez você possa visitar alguns lugares do seu passado."

    k "Eu não tenho… um bom passado ou boas lembranças nessa cidade."

    "A conversa se encerra e o silêncio paira novamente sobre os dois."

    "Miyagi pega um livro para ler. Kusunoki volta a se sentar no chão do apartamento, sem dizer nada."

    stop music fadeout 2.0

    scene bg escola with fade
    $ set_hora("PM 09:00")

    play ambiente "audio/sfx/amb_noite_capsula.mp3" fadein 2.0

    "Na noite do mesmo dia, os dois vão até a escola."

    "Kusunoki se lembra do local exato onde a cápsula foi enterrada, em um terreno mais afastado da escola."

    play sound "audio/sfx/sfx_pa_capsula.mp3"

    "Ele começa a cavar."

    pause 4.0

    stop sound fadeout 1.5

    "Ao desenterrar e abrir a cápsula, ele vê as cartas de todos os antigos colegas de turma. Algumas estão mais conservadas que outras, mas todas legíveis."

    "Há também um mapa da sala com os nomes de todos os colegas daquele ano, com setas apontando para o melhor amigo de cada aluno. Uma teia de amizades da turma."

    "Ironicamente, o único nome isolado na folha é o de Kusunoki. Ninguém o apontou como amigo, nem o mencionou nas cartas."

    "Não há nenhuma carta com o nome de Himeno, e nem o nome dela aparece na teia de amizades. Se aparecesse, ela o teria colocado como amigo."

    "Além das cartas, há uma foto de toda a turma daquele ano."

    "Kusunoki pega a foto, enterra a cápsula novamente e vai embora para pegar o último metrô da noite."


label cap1_metro:

    scene bg rua_vazia with fade

    play ambiente "audio/sfx/amb_noite_cidade.mp3" fadein 2.0

    "Depois de uma caminhada em silêncio entre os dois, Miyagi diz calmamente."

    m "Espero que entenda agora… Você não deve se apegar demais ao seu passado, como fez agora."

    "Kusunoki sente o impulso de contrariar ou negar a fala dela, mas só consegue pensar…"

    pensa "Ela está certa…"

    nvl clear

    "Ele pensa isso com uma expressão amarga e levemente irritada."

    "Miyagi continua, com tom neutro e cirúrgico."

    m "Você negligenciou todos eles."

    m "Você ao menos enviou uma carta para a senhorita Himeno?"

    m "Depois do ensino médio, você tentou falar com o senhor Akihiko?"

    m "Você tentou conversar e ser amigo de algum colega da sua sala?"

    m "Sinto muito por lembrar, mas… você não acha que se apegar ao passado e se culpar agora só lhe trará um remorso sem fruto algum de mudança?"

    "Kusunoki fica em completo silêncio, com o rosto fechado, como em estado de negação, como se nem ao menos tivesse ouvido."

    pause 3.0

    scene bg metro with fade
    $ set_hora("PM 10:00")

    stop ambiente fadeout 1.5

    play sound "audio/sfx/sfx_metro_fim_capitulo.mp3"

    "Os dois pegam o último metrô da noite. O vagão está vazio, apenas com Kusunoki e Miyagi."

    "Miyagi se senta um pouco mais afastada e começa a ler um livro para passar o tempo."

    "Depois de longos minutos em silêncio, Kusunoki tira do bolso a foto da turma de quando tinha dez anos."

    "Ele olha atentamente para cada colega. Muitos ele nem reconhece. Mas, ao olhar para si mesmo aos 10 anos, ele pensa consigo…"

    pensa "A vida inteira… eu achei que seria alguém importante."
    pensa "Achei que me tornaria diferente dos outros."
    pensa "No fim…"
    pensa "não me tornei nada."

    nvl clear

    "A foto começa a ficar manchada com algumas gotas. Kusunoki começa a chorar."

    "Seus olhos lacrimejam em silêncio, sem fazer nenhum barulho. Ele tenta ao máximo não chorar na frente de Miyagi e se recompor rapidamente."

    "Miyagi apenas o observa de modo discreto, fingindo que ainda lê seu livro e que não percebeu sua tristeza, sem dizer uma única palavra."


label cap1_fim:

    stop sound fadeout 2.0

    scene black with fade

    $ renpy.movie_cutscene("movies/transicao_cap1.mp4")

    scene black

    "Fim da versão Beta. O Capítulo 2 está em desenvolvimento."

    return