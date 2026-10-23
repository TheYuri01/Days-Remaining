# Título do jogo na janela
define config.name = _("Days Remaining")
define config.window_title = _("Days Remaining")

init python:
    renpy.add_layer("scene_matte", below="master")

# Imagem do menu principal
define gui.main_menu_background = "images/ui/menu_personagem.png"