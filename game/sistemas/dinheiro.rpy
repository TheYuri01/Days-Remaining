# Sistema de dinheiro. Fonte única: store.dinheiro (core/variaveis.rpy).

init python:
    def ganhar(valor):
        """Soma valor ao saldo atual."""
        store.dinheiro = store.dinheiro + int(valor)

    def gastar(valor):
        """Subtrai valor do saldo, sem permitir negativo."""
        novo = store.dinheiro - int(valor)
        store.dinheiro = max(0, novo)

    def texto_dinheiro():
        """Formata o saldo para o HUD: '¥ 300.000'."""
        return "¥ {:,}".format(store.dinheiro).replace(",", ".")