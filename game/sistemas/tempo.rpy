#avanço de hora e de dias

init python:
    hora_atual = "06:40"
    dias_restantes = "11.051"

    def set_hora(texto):
        global hora_atual
        hora_atual = texto

    def set_dias(texto):
        global dias_restantes
        dias_restantes = str(texto)
