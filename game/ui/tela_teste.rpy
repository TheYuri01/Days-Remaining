# Tela do teste psicológico (Cap. I) — uma pergunta por vez, 3 alternativas.

screen tela_teste(pergunta):

    modal True
    zorder 200

    add Solid("#0d0d0d")

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 40
        xsize 1200

        text pergunta["texto"]:
            xalign 0.5
            textalign 0.5
            size 40
            color "#e0e0e0"

        null height 20

        textbutton "Sim":
            xalign 0.5
            action Return("sim")

        textbutton "Não":
            xalign 0.5
            action Return("nao")

        textbutton "Nenhum dos dois":
            xalign 0.5
            action Return("nenhum")