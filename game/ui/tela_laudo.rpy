# Tela de exibição de laudo (fundo escuro, título e texto centralizados).

screen tela_laudo(titulo, texto):

    modal True
    zorder 200

    add Solid("#0d0d0d")

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 40
        xsize 1400

        text titulo:
            xalign 0.5
            textalign 0.5
            size 56
            color "#ffffff"

        text texto:
            xalign 0.5
            textalign 0.5
            size 32
            color "#c0c0c0"

    # Avança com clique ou Enter.
    key "dismiss" action Return()
    button:
        xfill True
        yfill True
        background None
        action Return()