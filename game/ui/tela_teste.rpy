# Tela do teste psicológico (Cap. I) — uma pergunta por vez, 3 alternativas.

screen tela_teste(pergunta):

    modal True
    zorder 200
    style_prefix "confirm"

    use option_modal:

        vbox:
            xalign 0.5
            spacing 24
            xsize 1400

            text pergunta["texto"]:
                xalign 0.5
                textalign 0.5
                xsize 1400
                size 40
                color "#e0e0e0"

            textbutton "Sim":
                xalign 0.5
                xsize 560
                ysize 72
                text_xalign 0.5
                action Return("sim")

            textbutton "Não":
                xalign 0.5
                xsize 560
                ysize 72
                text_xalign 0.5
                action Return("nao")

            textbutton "Nenhum dos dois":
                xalign 0.5
                xsize 560
                ysize 72
                text_xalign 0.5
                action Return("nenhum")