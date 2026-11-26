define PALAVRAS_TESTE = [
    {"id": "solidao", "texto": "Solidão", "peso": -2},
    {"id": "arrependimento", "texto": "Arrependimento", "peso": -2},
    {"id": "inseguranca", "texto": "Insegurança", "peso": -2},
    {"id": "medo", "texto": "Medo", "peso": -2},
    {"id": "vazio", "texto": "Vazio", "peso": -2},
    {"id": "culpa", "texto": "Culpa", "peso": -2},
    {"id": "nostalgia", "texto": "Nostalgia", "peso": -1},
    {"id": "rejeicao", "texto": "Rejeição", "peso": -2},
    {"id": "fracasso", "texto": "Fracasso", "peso": -2},
    {"id": "ansiedade", "texto": "Ansiedade", "peso": -1},
    {"id": "cansaco", "texto": "Cansaço", "peso": -1},
    {"id": "distancia", "texto": "Distância", "peso": -1},
    {"id": "esperanca", "texto": "Esperança", "peso": 2},
    {"id": "carinho", "texto": "Carinho", "peso": 1},
    {"id": "coragem", "texto": "Coragem", "peso": 2},
    {"id": "mudanca", "texto": "Mudança", "peso": 1},
    {"id": "confianca", "texto": "Confiança", "peso": 2},
    {"id": "liberdade", "texto": "Liberdade", "peso": 1},
    {"id": "acolhimento", "texto": "Acolhimento", "peso": 2},
    {"id": "futuro", "texto": "Futuro", "peso": 1},
]

init python:
    def alternar_palavra(selecionadas, palavra_id):
        if palavra_id in selecionadas:
            selecionadas.remove(palavra_id)
        else:
            selecionadas.append(palavra_id)

    def pontuar_palavras(selecionadas):
        pesos = {palavra["id"]: palavra["peso"] for palavra in PALAVRAS_TESTE}
        return sum(pesos[palavra_id] for palavra_id in selecionadas)

label selecao_palavras:

    $ palavras_disponiveis = list(PALAVRAS_TESTE)
    $ renpy.random.shuffle(palavras_disponiveis)
    $ palavras_disponiveis = palavras_disponiveis[:12]
    $ palavras_selecionadas = renpy.call_screen("tela_palavras", palavras=palavras_disponiveis)
    $ perfil_palavras = "preso_ao_pessimismo"
    $ pontuacao_palavras_teste = pontuar_palavras(palavras_selecionadas)

    return


label mostrar_laudo_palavras:

    $ laudo_palavras = LAUDOS["preso_ao_pessimismo"]
    call screen tela_laudo(titulo=laudo_palavras["titulo"], texto=laudo_palavras["texto"])

    return
