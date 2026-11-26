# Sistema de tempo e contador de dias restantes.
# dias_restantes é um inteiro (core/variaveis.rpy).

init python:
    def set_hora(valor):
        """Define o horário exibido no HUD."""
        store.hora_atual = str(valor)

    def set_dias(valor):
        """Define o contador de dias restantes. Aceita int ou str numérica."""
        store.dias_restantes = int(valor)

    def formatar_dias():
        """Retorna o contador formatado para o HUD: '90 dias'."""
        return "%d dias" % store.dias_restantes

    def passar_dias(quantidade):
        """Decrementa o contador (usado em transições de tempo)."""
        store.dias_restantes = max(0, store.dias_restantes - int(quantidade))