# Variáveis globais do jogo.
# HUD
default hora_atual = "AM 06:40"
# TODO decisão: confirmar valor do contador antes da venda (GDD: 30 anos + 3 meses ≈ 11.051 dias)
default dias_restantes = 11051
default dinheiro = 0

# Escolhas do Capítulo I
default escolha_ligacao = None    # "certa" ou "errada"
default reacao_futuro = None      # "silencio", "pergunta" ou "resignado"

# Teste psicológico (Cap. I)
default teste_sim = 0
default teste_nao = 0
default teste_nenhum = 0
default perfil_teste = None

# Seleção de palavras (Cap. II)
# TODO sistema: implementação é do módulo de sistemas (fora da parte de roteiro)
default perfil_palavras = None

# Escolhas do Capítulo II
default musica_escolhida = None   # "faixa_1", "faixa_2" ou "faixa_3"
default akihiko_motivo = None     # "antes", "amigo" ou "importante"