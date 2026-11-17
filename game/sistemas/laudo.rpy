# Exibição de laudos (teste psicológico do Cap. I e seleção de palavras do Cap. II).

# TODO decisão: demais laudos (o GDD só define este por enquanto).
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
}


label mostrar_laudo:

    $ laudo = LAUDOS.get(perfil_teste)
    if laudo is None:
        # Fallback seguro: se o perfil não bater, usa o único definido.
        $ laudo = LAUDOS["buscar_o_que_nao_tem_resposta"]

    call screen tela_laudo(titulo=laudo["titulo"], texto=laudo["texto"])

    return