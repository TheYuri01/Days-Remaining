# Introdução do jogo: da aula até a avaliação da expectativa de vida.

image bg livraria = "images/bg/livraria.png"
image bg ceu_bonito = "images/bg/ceu_bonito.png"
image bg entardecer = "images/bg/entardecer.png"
image bg rua_vazia = "images/bg/rua_vazia.png"
image bg noite_estrelada = "images/bg/noite_estrelada.png"

label intro:

    # 1. AULA

    play music "audio/music/menu.mp3" fadein 2.0

    play sound "audio/sfx/amb_sala_aula.mp3" loop

    scene black with fade

    "Uma professora pergunta para a turma."

    p "Se a vida humana tivesse um valor monetário, quanto valeria?"

    play music "audio/music/where_we_used_to_play.mp3" fadein 2.0

    "Uma aluna levanta a mão e responde que um assalariado ganha cerca de 100 a 300 milhões de ienes ao longo da vida."

    "Ela desconsidera impostos e gastos pessoais e conclui que esse seria o valor de uma vida."

    aluno "Mas o que aconteceria se eu vendesse tudo?"

    "A professora explica que não é preciso vender tudo. Ela gostaria de ver o raciocínio de cada aluno."

    p "Se alguém oferecesse isso, quanto você daria para cada ano de sua vida?"

    "A professora deixa claro que não há resposta certa. Ela quer saber o raciocínio de cada estudante."

    "Os alunos começam a conversar em voz baixa, até que uma garota diz em voz alta que não se pode atribuir valor à vida de uma pessoa."

    gar "Não dá para dar valor à vida de ninguém."

    stop music

    pensa "Se estivéssemos falando da vida dela..."
    pensa "Sim, eu não daria nenhum valor."

    nvl clear

    p "Não existe resposta certa para essa pergunta."
    p "Mas deve existir uma resposta certa."

    "Dez anos depois, Kusunoki descobriria que uma resposta certa realmente existia."

    stop sound

    # 2. PRESENTE

    play music "audio/music/snow_valley.mp3" fadein 2.0

    scene black with fade

    "A vida de Kusunoki no presente não estava indo bem."

    "Ele mora sozinho em um apartamento comum e estava seriamente quebrado."

    "Ele recebe uma mensagem do chefe: o lugar onde trabalha vai fechar, e ele deve descansar e procurar outro emprego."

    "Kusunoki decide vender sua coleção de mangás, livros, jogos e outros pertences."

    "Não são coisas aleatórias: são coleções que ele montou com cuidado ao longo dos anos, e que significavam muito para ele."

    # 3. LIVRARIA

    scene bg livraria with fade

    "Kusunoki vai até uma livraria para vender suas coleções."

    ve "Você vai se mudar, rapaz?"

    k "Não. Eu só preciso do dinheiro."

    ve "Então vou levar alguns minutos para avaliar tudo."

    scene bg ceu_bonito with dissolve

    "Kusunoki sai da loja e espera do lado de fora, olhando para o céu."

    scene bg livraria with dissolve

    "O balconista termina a avaliação e entrega o dinheiro."

    "Kusunoki já está indo embora quando ouve uma voz atrás dele."

    ve "Ei, garoto. Eu tenho algo a dizer a você..."

    ve "Se você está precisando de dinheiro, estaria disposto a vender seu tempo de vida?"

    "Kusunoki fica confuso, mas escuta em silêncio."

    ve "Vejo pela sua coleção que você tem bom gosto e que tudo está muito bem cuidado."

    ve "Se precisar de ajuda, há uma loja nesta cidade, no quarto andar de um prédio próximo daqui, que realmente compra tempo de vida."

    ve "Mas só vá se precisar."

    ve "Não sei todos os detalhes. Parece que eles medem o valor do tempo de vida pelo quanto a sua vida será gratificante."

    # 4. LOJA DE JOGOS

    "Kusunoki acha que aquilo é um golpe ou uma piada."

    "Mas algo parecido acontece na loja de jogos, onde o atendente também comenta sobre uma loja que compra tempo de vida."

    pensa "Duas pessoas diferentes contando a mesma história."
    pensa "E apontando para o mesmo lugar."
    pensa "Isso é muito estranho. Vou dar uma olhada."

    nvl clear

    # 5. EMPRESA

    scene bg rua_vazia with fade

    play sound "audio/sfx/amb_noite_cidade.mp3" loop

    "Kusunoki encontra o prédio e sobe até o quarto andar."

    scene black with fade

    "Ele abre a porta e se depara com uma atendente."

    ae "Bem-vindo. Seu tempo, sua saúde ou sua expectativa de vida?"

    "Kusunoki fica em silêncio, completamente imóvel."

    ae "Precisamos avaliar sua expectativa de vida. Isso leva algumas horas."

    ae "Volte depois, por favor."

    "Kusunoki decide esperar do lado de fora do prédio."

    scene bg entardecer with dissolve

    "Ele se senta em um banco e lembra da pergunta que a professora fez dez anos atrás."

    pensa "Naquela época, eu achava que um trabalhador ganha até 300 milhões de ienes."
    pensa "E que a minha vida valia muito mais que isso."
    pensa "Eu era o aluno mais inteligente da turma. Achava que um dia seria rico ou famoso."

    nvl clear

    pensa "Agora, prestes a estimar quanto vale minha vida, eu estou sendo mais realista."
    pensa "Espero que ela valha pelo menos 300 milhões."

    nvl clear

    pensa "Mas eu lembro da garota que disse que não se pode dar valor à vida de alguém."
    pensa "E lembro do meu pensamento sobre a vida dela."
    pensa "Agora ele me parece muito desagradável."

    nvl clear

    "Depois de algumas horas, Kusunoki volta à empresa."

    stop sound

    scene black with fade

    ae "Sr. Kusunoki, sua avaliação foi concluída."

    stop music

    pensa "Sr. Kusunoki?"
    pensa "Eu não disse meu nome em nenhum momento e não dei nenhuma identificação."
    pensa "Mas esse lugar opera além do senso comum."
    pensa "Esse é o menor dos problemas."

    nvl clear

    "Silêncio total."

    "Ele olha o documento de avaliação: Valor estimado: ¥ 300.000."

    pensa "Se eu vivesse 80 anos, 300 mil ienes por ano seriam cerca de 24 milhões de ienes..."

    nvl clear

    ae "Deram a você um mínimo de 10.000 ienes por ano."

    ae "Você tem 30 anos e três meses restantes, então pode sair com até 300 mil ienes."

    pensa "Minha vida inteira, mais de 30 anos, não vale quase nada."

    nvl clear

    "Kusunoki fica imóvel, tentando processar o que lê."

    k "Por que o valor é tão baixo?"

    ae "Eu não sei todos os detalhes. As avaliações são definidas por um órgão de consultoria separado."

    ae "Em geral, o valor é baseado em quão feliz sua vida será, no quanto você faz os outros felizes, no que você constrói, nas suas realizações, nas suas escolhas."

    ae "E em como você se comporta diante das pessoas e da sociedade."

    ae "Em outras palavras, se você não for feliz, não deixar ninguém feliz, não concluir nenhum sonho e não contribuir para a sociedade ou para as pessoas que conhece..."

    ae "... Como você espera que sua vida tenha algum valor?"

    jump cap1_kusunoki