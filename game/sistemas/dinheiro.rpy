#funções para somar e gastar ¥

init python:
    #variável global de dinheiro
    dinheiro_atual = 0

    def ganhar(valor):
        global dinheiro_atual
        dinheiro_atual += valor

    def gastar(valor):
        global dinheiro_atual
        dinheiro_atual -= valor
        if dinheiro_atual < 0:
            dinheiro_atual = 0

    def texto_dinheiro():
        return f"¥ {dinheiro_atual:,}"

