# Capítulo 3 — Himeno.

define garcom = Character("Garçom")

label cap3_himeno:

    $ set_dias(60)
    $ set_hora("AM 10:00")

    call screen tela_capitulo(3, "Himeno")

    play music "audio/music/OST_15 - CAPÍTULO III - HIMENO.MP3" fadein 2.0

    scene scene_background
    show bg apartamento at background_in_frame with fade

    k "Como Himeno está agora? Você pode me contar?"

    m "… Isso será duro."

    k "Eu ainda quero saber."

    m "Entendo. Então vou contar a você sobre a vida dela ao longo dos dez anos em que vocês ficaram separados."

    m "Muitas circunstâncias, principalmente problemas familiares, levaram a senhorita Himeno a abandonar a faculdade e se casar aos dezoito anos."

    m "Ela se separou e agora está sozinha. Daqui a cerca de três anos, ela morrerá por suicídio."

    "Kusunoki se lembra da promessa que Himeno fez no festival da escola, dez anos atrás."

    h "Sim, esse “algo” vai, sem dúvida, acontecer no verão."

    "O que a Himeno e eu estávamos esperando…"

    h "Daqui a dez anos, algo muito bom vai nos acontecer. Finalmente poderemos sentir que valeu a pena ter vivido."

    "Era “algo” que validava a minha existência…"

    h "Em dez anos, vamos ficar muito ricos e famosos. Tanto que nem nossos colegas vão sentir inveja de nós."

    "“Algo” que compensaria tudo…"

    h "E se isso não acontecer… nada disso vai valer a pena. Nada."

    scene scene_background
    show bg apartamento at background_in_frame with fade

    "Em casa, Kusunoki tira do bolso a carta que escreveu para si mesmo dez anos atrás, retirada da cápsula do tempo."

    "Ele decide lê-la."

    "じゅうねんごのじぶんへ：これをやりとげるために、たよりにできるのはきみだけだ。おかねもちになって、ゆうめいになったか、じんせいでなにかいみのあることをしたことをねがっている。でも、たとえそうなっていなくても、ひめのにあってほしい。だって、ひめのがいなければ、ぼくにはきぼうがないから。"

    "Para mim daqui a dez anos:"
    "Você é a única pessoa com quem posso contar para fazer isso."
    "Espero que tenha se tornado rico e famoso ou feito algo significativo na vida."
    "Mas, mesmo que isso não tenha acontecido, quero que você se encontre com Himeno."
    "Porque eu não tenho esperança sem ela."

    "Kusunoki entrega a carta para Miyagi."

    m "Você foi surpreendentemente honesto. Então, o que pretende fazer?"

    k "Me encontrar com Himeno. Esse pedido foi feito por mim mesmo há dez anos… quero honrá-lo."

    k "Claro, isso pode só me trazer mais dor. Mas, até ver isso com meus próprios olhos, não posso desistir."

    k "Só mais uma vez quero falar com ela e, como agradecimento por tudo que fez por mim, quero dar a ela os meus ¥ 300.000."

    scene scene_background
    show bg rua_residencial at background_in_frame with fade
    $ set_hora("PM 04:00")
    $ passar_dias(1)

    "17/11/2016."
    "Alguns dias se passam."

    scene scene_background
    show bg casa_himeno at background_in_frame with fade

    "Kusunoki e Miyagi estão diante da casa de Himeno."

    k "É essa casa. Acho que ela nunca se mudou daqui."

    "Não parece haver ninguém em casa."

    play music "audio/music/OST_16 - CAPÍTULO III - DO ENCONTRO NA ESCADARIA ATÉ A CENA DO MIRANTE.MP3" fadein 2.0

    scene scene_background
    show bg festival_templo at background_in_frame with fade

    "Os dois decidem passar o tempo em um festival próximo."

    scene scene_background
    show bg festival_atual at background_in_frame with fade
    "Kusunoki não espera nada; só não quer voltar para casa tão cedo."

    scene scene_background
    show bg barracas_festival at background_in_frame with fade

    scene scene_background
    show bg caminho_himeno at background_in_frame with fade

    "Então ele vê Himeno subindo as escadas por onde estava."

    "Algumas coisas são boas demais para ser verdade… isso é o que dizem."
    "Ainda assim, mesmo que as pessoas não percebam por conta própria, aquilo era real."
    "Ela parecia diferente, mais cansada, mas era ela."

    k "Himeno?"

    h "Kusunoki?"

    "Depois de conversar com Himeno, mal consigo lembrar o que falei."
    "Eu estava tão feliz que provavelmente falei sem pensar. Mas não importava o assunto."
    "Eu dizer alguma coisa e Himeno responder era tudo que eu queria."
    "Ela não parecia ter vindo ao festival; provavelmente estava indo trabalhar e só passou por ali."

    h "Eu adoraria conversar mais, mas já tenho que ir."

    k "Ah, tudo bem. Quer beber ou fazer alguma coisa depois?"

    h "Eu não bebo… mas seria bom comer alguma coisa em algum lugar."

    k "Com certeza."

    "Combinamos de jantar dali a dois dias. Nos despedimos e cada um seguiu seu caminho."

    m "… Olha, isso foi legal. Eu não esperava que as coisas fossem assim."

    k "Nem eu. Foi bom demais para ser verdade, não acha?"

    m "Sim… suponho que, às vezes, seja verdade."

    k "Talvez as coisas estejam melhorando."

    m "Sim, é possível."

    scene scene_background
    show bg apartamento at background_in_frame with fade
    $ set_hora("AM 10:00")
    $ passar_dias(1)

    "18/11/2016."

    k "Tenho um pedido… um pouco diferente para fazer a você."

    m "Eu não bebo."

    k "Não é isso. Hoje quero que me ajude a me preparar para ver Himeno amanhã."

    m "Preparar você? De que jeito?"

    k "Eu sei que seria inútil esconder qualquer coisa de você, então vou ser honesto."

    k "Em vinte anos, nunca tive uma amiga além de Himeno. Se eu me encontrasse com ela amanhã, provavelmente a incomodaria e estragaria tudo."

    k "Queria que você fosse hoje ao centro comigo e me ajudasse. Mas só se você quiser."

    m "Bom, não me importo… mas, na prática, imagino que haveria problemas."

    k "Ah, entendi. Porque só eu consigo ver você."

    m "Sim."

    k "Não é um problema. Por que eu deveria me importar com o que as pessoas pensam? O que importa é que Himeno tenha uma boa impressão de mim."

    k "Mesmo que todo mundo me ache estranho, desde que Himeno goste um pouco de mim, fico satisfeito."

    m "Entendo."

    scene scene_background
    show bg distrito_comercial at background_in_frame with fade

    "Eles vão ao centro da cidade comprar roupas novas, perfume e um relógio; Kusunoki também corta o cabelo."

    scene scene_background
    show bg rua_comercial at background_in_frame with fade

    m "Entendi. Vou interpretar como quiser. Para mim, parece até um elogio."

    k "Não há necessidade de dizer cada pensamento seu em voz alta."

    m "Eu sei."

    "Amanhã vou me encontrar com alguém importante."

    "Quando Miyagi o vê novamente, ela diz:"

    m "Você é quase uma pessoa completamente diferente de ontem."

    k "É, realmente não pareço um cara avaliado em dez mil ienes por ano, não é?"

    m "De fato."

    k "Posso começar a interpretar?"

    m "Como quiser."

    k "Certo… Você ter aparecido foi a melhor coisa que já aconteceu na minha vida."

    k "E, quando saiu da minha vista, foi a pior coisa. Agora, dependendo da sua resposta, posso ter um novo melhor ou pior momento."

    m "Foi uma abordagem bem natural para uma cantada tão cheia de voltas."

    k "Mas então, como você acha que Himeno responderia?"

    m "Se fosse a senhorita Himeno?"

    k "Ela diria: “O que significa isso tão de repente?” e tentaria rir logo depois."

    m "Entendi… e se fosse Miyagi?"

    k "… Não entendi o que quis dizer."

    m "Era brincadeira, não se preocupe."

    scene scene_background
    show bg parque at background_in_frame with fade

    "Os dois vão a um parque cheio de gente."

    scene scene_background
    show bg caminho_parque at background_in_frame with fade

    "No alto, há um mirante."

    scene scene_background
    show bg mirante at background_in_frame with fade

    k "A primeira vez que vim aqui, Himeno estava comigo."

    k "Aquele corrimão, no topo, tinha exatamente a altura para uma criança subir. Ela tentou escalar, mas percebi o espaço além da grade."

    k "Quando Himeno estava prestes a cair, consegui segurá-la pelo braço. Na pressa, arranhei o meu, mas evitei que ela caísse."

    "Enquanto eu treinava com Miyagi, algumas pessoas nos olhavam como se eu estivesse falando com o vento."
    "Elas me olhavam como se eu estivesse insano… mas acho que não me importava."

    scene scene_background
    show bg restaurante_encontro at background_in_frame with fade
    $ set_hora("PM 06:00")
    $ passar_dias(1)

    play music "audio/music/OST_17 - CAPÍTULO III - ENCONTRO COM HIMENO.MP3" fadein 2.0

    "19/11/2016 — domingo."
    "Kusunoki chega quinze minutos antes ao restaurante, um dos mais caros em que já entrou."

    "Himeno já está esperando. Mesmo depois de dez anos, ela está muito bonita."

    menu:
        "Pedir sashimi de otoro":
            $ prato_escolhido = "otoro"
            h "Otoro…? É a parte mais nobre do atum, não é?"
            h "É tão delicado… quase parece que derrete antes mesmo de mastigar."
            h "Você escolheu algo realmente especial, Kusunoki."
        "Pedir wagyu":
            $ prato_escolhido = "wagyu"
            h "Wagyu? Não é aquela carne japonesa extremamente sofisticada?"
            h "Nossa… olha só essas pequenas linhas de gordura. É quase uma obra de arte."
        "Pedir kaiseki ryori":
            $ prato_escolhido = "kaiseki"
            h "Kaiseki? Então teremos vários pratos pequenos, cada um preparado de maneira diferente?"
            h "É interessante… parece que até a disposição dos alimentos tem um significado."
            h "Quero experimentar tudo com calma. Seria uma pena apressar uma refeição assim."
        "Pedir gyokuro":
            $ prato_escolhido = "gyokuro"
            h "Gyokuro… você escolheu um chá?"
            h "Dizem que ele tem um sabor particular, um pouco adocicado e com bastante umami."
            h "Acho que podemos aproveitar o momento enquanto ele não chega."

    garcom "Já volto com o seu pedido. Com licença."

    h "Enquanto a comida não chega, gostaria de saber o que você tem feito durante todos esses anos, Kusunoki."

    k "Eu gostaria de ouvir você primeiro, Himeno."

    h "Não, eu realmente quero ouvir você primeiro."

    k "Entendo… bem, isso não vai ser muito interessante."

    "Comecei a contar sobre o ensino fundamental II e o ensino médio, sobre minhas notas caindo na faculdade e sobre como frequentei uma escola preparatória excelente, mas acabei não cursando uma faculdade mediana."

    "Também contei que não tocava em um lápis para desenhar desde os dezoito anos."

    "Terminei em menos de cinco minutos. Quase não havia nada na minha vida que valesse a pena mencionar."

    h "Então você desistiu da arte? Que pena… eu gostava dos seus desenhos, Kusunoki."

    h "Você desenhava o tempo todo e fazia coisas impressionantes como se não fosse nada. Eu nunca chegaria perto."

    k "Você nunca disse que gostava dos meus desenhos."

    h "Na época, eu não queria admitir que você tinha outros talentos além de estudar."

    k "Nós éramos quase iguais na escola. Lembro que você era a melhor da turma, mas parecia que os adultos sempre cobriam a pequena Himeno de elogios."

    h "É… acho que ninguém imaginaria que uma garota como eu largaria a faculdade."

    k "… Largou a faculdade?"

    h "É. Então você não sabia, afinal."

    "Eu já sabia disso por Miyagi, e era ainda mais triste ouvir dela."
    "Himeno explicou os acontecimentos que a levaram a abandonar os estudos. O que contou era igual ao que Miyagi havia dito."
    "Queria que cada palavra fosse mentira. Mas era tudo verdade. Doía muito ouvir, mesmo que eu já soubesse."

    h "Acho que eu era infantil. Não aguentava a menor imperfeição, então estraguei tudo."

    h "Quando tinha dez anos, eu era razoavelmente inteligente. Talvez isso tenha feito nascer a ideia de que eu não precisava amadurecer."

    h "Mesmo agora, continuo sendo aquela sonhadora de dez anos, enquanto todo mundo mudava ao meu redor."

    h "E você, Kusunoki? Tenho certeza de que mudou bastante nesses dez anos."

    k "… Você não é a única que não mudou, Himeno."

    k "Desde o dia em que nos separamos, eu também não mudei nada."

    "Eu sabia como ela poderia reagir, mas comecei a falar sem pensar."

    "Passei anos sem nada pelo que viver, atravessando dias vazios e solitários. Parecia que o mundo existia apenas para me decepcionar."

    "Eu me sentia morto por dentro. Arrependo-me até hoje de ter pensado assim quando tinha dez anos."

    "Mas, por algum motivo, não conseguia parar de falar."

    k "… Eu vendi minha expectativa de vida por dez mil ienes por ano."

    "Deixei sair, de uma só vez, a confusão, a tristeza e a dor que se acumularam dentro de mim."

    "Falei sobre a loja que compra expectativa de vida, o desespero de ver meu futuro vendido por tão pouco e o fato de ser seguido por uma observadora invisível."

    k "Você não pode vê-la, mas ela está bem aqui. O nome dela é Miyagi."

    k "Embora fale de forma direta, se você conversar com ela, verá que é realmente muito…"

    h "Kusunoki? Eu não quero ofender, mas… você tem noção de quão absurdo é o que está dizendo?"

    k "É. Tenho quase certeza de que sei o quão ridículo isso soa."

    h "Sim, é absurdo… mas, apesar disso, não acho que seja mentira."

    h "Nem que você tenha pouco tempo de vida, nem que haja uma garota observando você. Nós nos conhecemos há tempo suficiente para eu perceber se estivesse mentindo."

    h "É difícil de acreditar, mas consigo acreditar que você não está mentindo sobre a venda do seu tempo de vida."

    h "Sinto muito por fazer você falar primeiro. Na verdade, eu também estava escondendo algo…"

    "Himeno começa a tossir."

    h "Com licença, vou ao banheiro. Podemos continuar depois que a comida chegar."

    "A comida já chegou. Parece muito boa. Eu queria comer, mas era melhor esperar Himeno voltar."

    "Muito tempo se passa."

    "Procurei por ela no restaurante, mas não estava em lugar nenhum. Voltei ao meu lugar me sentindo muito mal."

    "Até a comida esfriou."

    scene scene_background
    show bg restaurante_encontro at background_in_frame with fade

    "Miyagi se senta no lugar de Himeno e começa a comer."

    m "Está bem saboroso, mesmo frio."

    k "Miyagi… seja honesta comigo. Por que Himeno foi embora?"

    m "Talvez… porque pensou que você ficou louco."

    "Um garçom se aproxima."

    garcom "Senhor, sua acompanhante pediu para lhe entregar isto."

    "Kusunoki recebe uma carta."

    k "Miyagi… você sabia disso e escondeu de mim?"

    m "Sim. Sinto muito."

    k "Não precisa se desculpar. Você me deixou ter um bom sonho."

    k "Vou pagar a conta. Vamos embora…"

    scene scene_background
    show bg viaduto at background_in_frame with fade

    play music "audio/music/OST_18 - CAPÍTULO III - CARTA DE HIMENO [CHUVA].MP3" fadein 2.0

    "Começa a chover. No caminho, em um viaduto, Kusunoki abre a carta de Himeno."

    "Para meu único amigo de infância:"
    "Eu pretendia morrer diante de você. Talvez diga que não percebeu, mas sempre desprezei você."
    "Quando tínhamos dez anos, também escrevi uma carta para a cápsula do tempo. Escrevi que estava cansada de tentar acompanhar você, que me incomodava ser comparada a você e que só queria que percebesse que havia algo errado comigo."
    "Joguei a carta fora antes de enterrarmos a cápsula. Não queria que você soubesse."
    "Eu me ressentia porque nunca percebeu meus pedidos de ajuda e porque parecia ser melhor do que eu em tudo."
    "Agora você surgiu diante de mim com tanta naturalidade. Eu não poderia odiá-lo mais."
    "Pensei em acabar com a minha vida porque agora você me considera alguém de quem não consegue abrir mão."
    "Mas, nesses dez anos, você ficou ainda mais perdido do que eu. Não adianta tentar me vingar."
    "Então vou simplesmente desaparecer. Talvez, enquanto lê esta carta, eu já não esteja mais aqui."
    "Adeus. Só espero que o que disse sobre restar pouco tempo de vida seja verdade."

    play music "audio/music/OST_19 - CAPÍTULO III - VIADUTO E FINAL DO CAPÍTULO III.MP3" fadein 2.0

    k "E, na minha vida original, Himeno teria conseguido a vingança dela, não é?"

    m "Correto. Ela teria feito isso diante dos seus olhos, Kusunoki. Era assim que pretendia compensar todo o ressentimento que sentia por você."

    m "Por isso tentei impedir desde o início."

    k "… Eu sou inútil. Vivi minha vida inteira na solidão para evitar me sentir assim, e nada mudou."

    k "Eu deveria ter confiado no meu próprio caminho."

    "Kusunoki pega todo o dinheiro que possui e o joga no rio, por cima do viaduto."

    k "Está feito…"

    "Miyagi abre o guarda-chuva e caminha atrás dele, sem dizer nada."

    m "Você vai se molhar."

    k "Pouco me importa."

    "Miyagi segura o guarda-chuva atrás dele para que não se molhe, mesmo que ela própria pegue um pouco de chuva."

    "Kusunoki está tão vazio que não percebe o gesto."

    "Quando percebe, pensa:"

    "Sinto culpa ao ver Miyagi nessa situação por minha causa."
    "Tenho pena dela por sofrer pelas minhas ações egoístas."
    "Quanto Miyagi me ajudou? Como eu estaria agora se ela não estivesse aqui?"

    "É por isso que preciso parar de causar problemas para ela."
    "Ela é gentil comigo porque vou morrer em breve. Isso não significa que tenha consideração por mim."

    "Vou voltar à minha vida de sempre, autossuficiente e sem expectativas, sem depender de ninguém."
    "Vou partir em silêncio."

    "Foi o que jurei, em segredo."

    $ dinheiro = 0
    stop music fadeout 2.0
    scene black with fade

    $ renpy.movie_cutscene("movies/TRANSIÇÃO CAPÍTULO III.webm")

    return