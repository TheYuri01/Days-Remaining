# Introdução: da aula até a avaliação da expectativa de vida.
# Coerente com GDD 1, 4.1 e 4.2.

label intro:

    # 1. AULA
    $ renpy.movie_cutscene("movies/CUTSCENE INTRODUÇÃO.webm")

    play music "audio/music/OST_02 - CAPÍTULO I - SALA DE AULA.MP3" fadein 2.0
    play ambiente "audio/sfx/amb_sala_aula.mp3" loop

    scene scene_background
    show bg sala_aula at background_in_frame with fade

    "Uma professora pergunta para a turma."

    p "Se a vida humana tivesse um valor monetário, quanto valeria?"

    "Uma aluna levanta a mão e responde que um assalariado ganha cerca de 100 a 300 milhões de ienes ao longo da vida."

    "Ela desconsidera impostos e gastos pessoais e conclui que esse seria o valor de uma vida."

    aluno "Mas o que aconteceria se eu vendesse tudo?"

    "A professora explica que não é preciso vender tudo. Ela gostaria de ver o raciocínio de cada aluno."

    p "Se alguém oferecesse isso, quanto você daria para cada ano de sua vida?"

    "A professora deixa claro que não há resposta certa. Ela quer saber o raciocínio de cada estudante."

    "Os alunos começam a conversar em voz baixa, até que uma garota diz em voz alta que não se pode atribuir valor à vida de uma pessoa."

    gar "Não dá para dar valor à vida de ninguém."

    stop music

    "Se estivéssemos falando da vida dela..."
    "Sim, eu não daria nenhum valor."

    nvl clear

    p "Não existe resposta certa para essa pergunta."
    p "Mas deve existir uma resposta certa."

    "Dez anos depois, quando Kusunoki completa 20 anos, ele descobriria que uma resposta certa realmente existia."

    stop ambiente

    # 2. PRESENTE
    play music "audio/music/OST_03 - CAPÍTULO I - APÓS O PRÓLOGO.MP3" fadein 2.0

    scene scene_background
    show bg apartamento at background_in_frame with fade

    "A vida de Kusunoki no presente não estava indo bem."

    "Ele mora sozinho em um apartamento comum e estava seriamente quebrado."

    "Ele recebe uma mensagem do chefe: o lugar onde trabalha vai fechar, e ele deve descansar e procurar outro emprego."

    "Kusunoki decide vender sua coleção de mangás, livros, jogos e outros pertences."

    "Não são coisas aleatórias: são coleções que ele montou com cuidado ao longo dos anos, e que significavam muito para ele."

    # 3. LIVRARIA
    scene scene_background
    show bg livraria at background_in_frame with fade

    "Kusunoki vai até uma livraria para vender suas coleções."

    ve "Você vai se mudar, rapaz?"

    k "Não. Eu só preciso do dinheiro."

    ve "Então vou levar alguns minutos para avaliar tudo."

    scene scene_background
    show bg ceu_bonito at background_in_frame with fade

    "Kusunoki sai da loja e espera do lado de fora, olhando para o céu."

    scene scene_background
    show bg livraria at background_in_frame with fade

    "O balconista termina a avaliação e entrega o dinheiro."

    "Kusunoki já está indo embora quando ouve uma voz atrás dele."

    ve "Ei, garoto. Eu tenho algo a dizer a você..."

    ve "Se você está precisando de dinheiro, estaria disposto a vender seu tempo de vida?"

    "Kusunoki fica confuso, mas escuta em silêncio."

    ve "Vejo pela sua coleção que você tem bom gosto e que tudo está muito bem cuidado."

    ve "Se precisar de ajuda, há uma loja nesta cidade, no quarto andar de um prédio próximo daqui, que realmente compra tempo de vida."

    ve "Mas caso você precise, você poderá ir lá. Eles realmente compram tempo de vida."

    ve "Não sei todos os detalhes. Parece que eles medem o valor do tempo de vida pelo quanto a sua vida será gratificante."

    # 4. LOJA DE JOGOS
    scene scene_background
    show bg loja_jogos at background_in_frame with fade

    "Kusunoki acha que aquilo é um golpe ou uma piada."

    "Mas algo parecido acontece na loja de jogos, onde o atendente também comenta sobre uma loja que compra tempo de vida."

    "Duas pessoas diferentes contando a mesma história."
    "E apontando para o mesmo lugar."
    "Isso é muito estranho. Vou dar uma olhada."

    nvl clear

    # 5. EMPRESA
    scene scene_background
    show bg predio_comercial at background_in_frame with fade

    play ambiente "audio/sfx/amb_noite_cidade.mp3" loop

    "Kusunoki encontra o prédio e sobe até o quarto andar."

    scene black with fade

    "Ele abre a porta e se depara com uma atendente."

    scene scene_background
    show bg sala_espera at background_in_frame with fade

    ae "Bem-vindo. Seu tempo, sua saúde ou sua expectativa de vida?"

    "Kusunoki fica em silêncio, completamente imóvel."

    ae "Precisamos avaliar sua expectativa de vida. Isso leva algumas horas."

    ae "Volte depois, por favor."

    "Kusunoki decide esperar do lado de fora do prédio."

    scene scene_background
    show bg banco_comercial at background_in_frame with fade

    "Ele se senta em um banco e lembra da pergunta que a professora fez dez anos atrás."

    "Naquela época, eu achava que um trabalhador ganha até 300 milhões de ienes."
    "E que a minha vida valia muito mais que isso."
    "Eu era o aluno mais inteligente da turma. Achava que um dia seria rico ou famoso."

    nvl clear

    "Agora, prestes a estimar quanto vale minha vida, eu estou sendo mais realista."
    "Espero que ela valha pelo menos 300 milhões."

    nvl clear

    "Mas eu lembro da garota que disse que não se pode dar valor à vida de alguém."
    "E lembro do meu pensamento sobre a vida dela."
    "Agora ele me parece muito desagradável."

    nvl clear

    "Depois de algumas horas, Kusunoki volta à empresa."

    stop ambiente

    scene scene_background
    show bg sala_espera at background_in_frame with fade

    ae "Sr. Kusunoki, sua avaliação foi concluída."

    stop music

    "Sr. Kusunoki?"
    "Eu não disse meu nome em nenhum momento e não dei nenhuma identificação."
    "Mas esse lugar opera além do senso comum."
    "Esse é o menor dos problemas."

    nvl clear

    "Silêncio total."

    "Ele olha o documento de avaliação."

    # TODO decisão: "valor estimado" ou "valor disponibilizado" (checklist GDD 5.3.2)
    "Valor estimado: ¥ 300.000."

    "Se eu vivesse 80 anos, 300 mil ienes por ano seriam cerca de 24 milhões de ienes..."

    nvl clear

    ae "Deram a você um mínimo de 10.000 ienes por ano."

    ae "Você tem 30 anos e três meses restantes, então pode sair com até 300 mil ienes."

    "Minha vida inteira, mais de 30 anos, não vale quase nada."

    nvl clear

    "Kusunoki fica imóvel, tentando processar o que lê."

    k "Por que o valor é tão baixo?"

    ae "Eu não sei todos os detalhes. As avaliações são definidas por um órgão de consultoria separado."

    ae "Em geral, o valor é baseado em quão feliz sua vida será, no quanto você faz os outros felizes, no que você constrói, nas suas realizações, nas suas escolhas."

    ae "E em como você se comporta diante das pessoas e da sociedade."

    ae "Em outras palavras, se você não for feliz, não deixar ninguém feliz, não concluir nenhum sonho e não contribuir para a sociedade ou para as pessoas que conhece..."

    ae "... Como você espera que sua vida tenha algum valor?"

    # A venda: 300.000 ienes recebidos, 90 dias restantes (3 meses).
    $ ganhar(300000)
    $ set_dias(90)

    jump cap1_kusunoki
    