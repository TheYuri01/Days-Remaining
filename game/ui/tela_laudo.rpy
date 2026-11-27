# Tela de exibição de laudo (fundo escuro, título e texto centralizados).

screen tela_laudo(titulo, texto):

    modal True
    zorder 200
    style_prefix "confirm"

    button:
        xfill True
        yfill True
        background None
        action Return()

    use option_modal:

        vbox:
            xalign 0.5
            spacing 30
            xsize 1400

            text titulo:
                xalign 0.5
                textalign 0.5
                size 56
                color "#ffffff"

            viewport:
                xsize 1400
                ysize 600
                scrollbars "vertical"
                mousewheel True
                draggable True

                text texto:
                    xalign 0.5
                    textalign 0.5
                    size 32
                    color "#c0c0c0"

    key "dismiss" action Return()