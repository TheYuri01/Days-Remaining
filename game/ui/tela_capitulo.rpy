# Tela de transição de capítulo (preta, com título e contador de dias).

screen tela_capitulo(numero, titulo):
    modal True
    zorder 200
    add Solid("#000000")
    vbox:
        xalign 0.5
        yalign 0.5
        spacing 30
        text "Capítulo [numero]":
            xalign 0.5
            textalign 0.5
            size 60
            color "#ffffff"
        text titulo:
            xalign 0.5
            textalign 0.5
            size 40
            color "#c0c0c0"
        text formatar_dias():
            xalign 0.5
            textalign 0.5
            size 32
            color "#888888"
    key "dismiss" action Return()
    button:
        xfill True
        yfill True
        background None
        action Return()