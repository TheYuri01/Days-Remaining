# Exibição de laudos (teste psicológico do Cap. I e seleção de palavras do Cap. II).

# Laudos dos três perfis do Capítulo I e do teste do Capítulo II.
define LAUDOS = {
    "buscar_o_que_nao_tem_resposta": {
        "titulo": "Buscar o que não tem resposta",
        "texto": (
            "Você tem inclinação para refletir profundamente sobre as coisas. "
            "Incapaz de encontrar satisfação nas respostas fornecidas pelos outros, "
            "você se sente impelido a buscar as suas próprias. "
            "Você gosta de momentos a sós para pensar, enquanto parece ter uma "
            "tendência a se sentir desconfortável perto de outras pessoas. "
            "Além disso, você tem uma forte preferência pela sua própria maneira de "
            "pensar, o que significa que pode ser bastante inflexível."
        ),
    },
    "preso_ao_pessimismo": {
        "titulo": "Preso ao Pessimismo",
        "texto": (
            "Você não é muito sensível à negatividade? "
            "Deve estar bastante deprimido neste momento e se sentindo uma verdadeira vítima. "
            "Além disso, você reluta em confrontar o passado. Não é o presente que deseja "
            "rejeitar, mas aquilo que já aconteceu: uma realidade que não pode ser desfeita. "
            "No seu caso, talvez seja melhor simplesmente aceitar o que aconteceu, sem "
            "enxergar os acontecimentos sob uma perspectiva totalmente positiva ou negativa."
        ),
    },
    "preso_ao_passado": {
        "titulo": "Preso ao passado",
        "texto": (
            "Você parece carregar por muito tempo aquilo que já aconteceu. "
            "Erros e decepções podem continuar pesando, mesmo quando não há como "
            "mudar o passado. Tente reconhecer o que sente sem transformar cada "
            "lembrança em uma sentença sobre quem você é ou sobre o que ainda pode viver."
        ),
    },
    "busca_de_reconhecimento": {
        "titulo": "À procura de reconhecimento",
        "texto": (
            "Você parece dar bastante importância à forma como os outros o enxergam. "
            "Às vezes, pode adaptar quem é para ser aceito ou esconder o que sente "
            "por receio de decepcionar alguém. Perceber esse desejo de pertencimento "
            "pode ajudar você a construir relações mais honestas, sem precisar provar "
            "o seu valor o tempo todo."
        ),
    },
}


label mostrar_laudo:

    $ laudo = LAUDOS.get(perfil_teste)
    if laudo is None:
        # Fallback seguro caso o perfil salvo não corresponda a um laudo.
        $ laudo = LAUDOS["buscar_o_que_nao_tem_resposta"]

    call screen tela_laudo(titulo=laudo["titulo"], texto=laudo["texto"])

    return