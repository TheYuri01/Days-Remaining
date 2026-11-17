# HUD mínimo: hora e dinheiro no canto inferior direito.
# (O nome do personagem já é exibido pela tela "say" padrão do screens.rpy.)

screen tela_hud():
    zorder 50
    frame:
        xalign 1.0
        yalign 1.0
        xoffset -30
        yoffset -30
        padding (20, 12)
        background Solid("#000000aa")
        vbox:
            spacing 4
            text "[hora_atual]":
                size 26
                color "#e0e0e0"
            text texto_dinheiro():
                size 26
                color "#e0e0e0"