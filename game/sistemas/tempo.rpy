#avanço de hora e de dias

init python:
    def set_hora(texto):
        global hora_atual
        hora_atual = texto

    def set_dias(texto):
        global dias_restantes
        dias_restantes = str(texto)
