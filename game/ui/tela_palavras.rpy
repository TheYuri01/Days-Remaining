screen tela_palavras(palavras):

    modal True
    zorder 200
    style_prefix "confirm"

    default selecionadas = []

    use option_modal:

        vbox:
            xalign 0.5
            spacing 32
            xsize 1400

            text "Escolha as palavras que melhor descrevem como você se sente agora.":
                xalign 0.5
                textalign 0.5
                size 36
                color "#e0e0e0"

            grid 4 3:
                xalign 0.5
                spacing 18

                for palavra in palavras:
                    textbutton palavra["texto"]:
                        xsize 300
                        action Function(alternar_palavra, selecionadas, palavra["id"])
                        selected palavra["id"] in selecionadas

            textbutton "Concluir":
                xalign 0.5
                xsize 420
                text_xalign 0.5
                action Return(selecionadas)
