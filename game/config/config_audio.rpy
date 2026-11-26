# Música do menu principal
define config.main_menu_music = "audio/music/OST_01 - MENU DO JOGO.MP3"

#canais de música e efeitos, volume padrão
#evita que um som interrompa outro
init python:
    renpy.music.register_channel("ambiente", mixer="sfx", loop=True)