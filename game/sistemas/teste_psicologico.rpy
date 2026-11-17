# Teste psicológico do Capítulo I (10 perguntas, 3 alternativas).
# Estrutura de dados + label chamado por cap1_teste.

# TODO decisão: pesos e tags definidos pela equipe.
# Por enquanto, Sim=Não=1, Nenhum=0, e o laudo é único (o GDD só define um).
define PERGUNTAS_TESTE = [
    {"id": 1,  "texto": "Você tende a se deixar levar pelas emoções?",
     "sim": ("emocao", 1), "nao": ("racional", 1), "nenhum": ("neutro", 0)},
    {"id": 2,  "texto": "Você é facilmente influenciado pelos outros?",
     "sim": ("influenciavel", 1), "nao": ("autonomo", 1), "nenhum": ("neutro", 0)},
    {"id": 3,  "texto": "Você gosta de lugares movimentados?",
     "sim": ("social", 1), "nao": ("reservado", 1), "nenhum": ("neutro", 0)},
    {"id": 4,  "texto": "Você gosta de ser o centro das atenções?",
     "sim": ("extrovertido", 1), "nao": ("introvertido", 1), "nenhum": ("neutro", 0)},
    {"id": 5,  "texto": "Você quase nunca tem dúvidas das escolhas que fez?",
     "sim": ("confiante", 1), "nao": ("inseguro", 1), "nenhum": ("neutro", 0)},
    {"id": 6,  "texto": "Você ainda se incomoda com erros que cometeu no passado?",
     "sim": ("arrependido", 1), "nao": ("resignado", 1), "nenhum": ("neutro", 0)},
    {"id": 7,  "texto": "Quando alguém tem uma opinião positiva sobre você, você se pergunta quanto tempo levará até que essa pessoa se decepcione?",
     "sim": ("desconfiado", 1), "nao": ("confiante", 1), "nenhum": ("neutro", 0)},
    {"id": 8,  "texto": "Mesmo um erro pequeno pode fazer com que você duvide das suas habilidades e do seu conhecimento?",
     "sim": ("autocritico", 1), "nao": ("seguro", 1), "nenhum": ("neutro", 0)},
    {"id": 9,  "texto": "Você finge ser quem não é para os outros?",
     "sim": ("mascarado", 1), "nao": ("autentico", 1), "nenhum": ("neutro", 0)},
    {"id": 10, "texto": "Você acredita que tudo vai dar certo a seu favor?",
     "sim": ("otimista", 1), "nao": ("pessimista", 1), "nenhum": ("neutro", 0)},
]

# TODO decisão: critérios para os demais laudos (o GDD não define).
# Por enquanto, sempre retorna o único laudo definido no GDD.
init python:
    def escolher_laudo():
        return "buscar_o_que_nao_tem_resposta"


label teste_psicologico:

    $ teste_sim = 0
    $ teste_nao = 0
    $ teste_nenhum = 0

    python:
        for pergunta in PERGUNTAS_TESTE:
            # A tela retorna "sim", "nao" ou "nenhum".
            resposta = renpy.call_screen("tela_teste", pergunta=pergunta)
            if resposta == "sim":
                store.teste_sim += 1
            elif resposta == "nao":
                store.teste_nao += 1
            else:
                store.teste_nenhum += 1

    $ perfil_teste = escolher_laudo()

    return