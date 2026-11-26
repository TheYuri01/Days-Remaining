# Changelog — Days Remaining

Registro do desenvolvimento prático do projeto, dia a dia. A ideia é mostrar a
evolução gradual: o que entrou, o que mudou e o que ficou pendente em cada dia
de trabalho.

---

## [Não lançado] — Versão Gold em desenvolvimento

### 26/11/2026

- **Escopo:** removido o Capítulo IV; a história do projeto seguirá até o Capítulo III.
- **Cap. II:** integrada a seleção de palavras e a exibição do laudo "Preso ao Pessimismo".
- **Cap. III:** implementado o trecho de roteiro fornecido para Himeno.

### 16/11/2026

- **Cap. II:** fechado o roteiro do capítulo em um arquivo único
  (`cap2_akihiko.rpy`), com os labels internos por seção (abertura, varanda,
  teste, cafeteria, copo, retorno, motivo, convergência, transição).
- **Cap. II:** marcados os pontos de integração com o módulo de sistemas com
  `# TODO sistema:` (seleção de palavras e laudo "Preso ao Pessimismo").
- **Docs:** criado o `docs/ASSETS_NECESSARIOS.md` com o checklist de imagens,
  músicas, sons, vídeos e fontes usados em `intro`, `cap1` e `cap2`.
- **Config:** `config.save_directory` trocado para `"DaysRemaining"`;
  adicionado comentário sobre o rollback no New Game Plus.

### 15/11/2026

- **Cap. II:** implementada a abertura com a escolha de 3 músicas (menu com
  faixas placeholder, com `# TODO asset` para as definitivas).
- **Cap. II:** implementada a cena da varanda e a falsa notificação no celular.
- **Cap. II:** implementado o teste de seleção de palavras (chamada comentada,
  aguardando o módulo de sistemas).
- **Cap. II:** implementado o laudo "Preso ao Pessimismo" (chamada comentada,
  aguardando o módulo de sistemas).

### 14/11/2026

- **Cap. II:** implementada a mensagem de Akihiko e a caminhada até a cafeteria.
- **Cap. II:** implementada a cena da cafeteria — a atendente, a invisibilidade
  de Miyagi, a conversa de 40 minutos e o comentário sobre o desenho.
- **Cap. II:** implementada a explosão do copo, com `sfx_vidro_quebrando.mp3`
  e `vpunch`.
- **Cap. II:** implementada a caminhada de volta, com o diálogo sobre "quem tem
  medo de perder você".

### 13/11/2026

- **Cap. II:** implementada a escolha de por que reencontrar Akihiko (3 opções:
  "antes", "amigo", "importante"), com falas próprias para cada ramo.
- **Cap. II:** implementada a convergência da conversa, com o diálogo sobre a
  "namorada falsa" e o "não é fácil conviver com você".
- **Cap. II:** implementada a transição para o Cap. III (Himeno), com o
  contador indo para 60 dias.

### 12/11/2026

- **Cap. I:** finalizadas as três opções de reação ao futuro que Kusunoki perdeu
  (silêncio, pergunta, resignado), com falas próprias para cada ramo.
- **Cap. I:** ajustada a cena da cápsula do tempo — o mapa de amizades agora
  aparece como imagem própria (`mapa_amizade.png`) e some depois da leitura.
- **Cap. I:** adicionado `set_dias(80)` no fim do capítulo, para bater com a
  tabela do GDD (90 → 80).
- **Cap. I:** trocada a mensagem final do capítulo para "Fim do Capítulo 1."

### 11/11/2026

- **Prólogo:** implementada a venda de 30 anos por ¥300.000 com
  `ganhar(300000)` e `set_dias(90)` antes do `jump` para o Cap. I.
- **Prólogo:** adicionado `# TODO decisão: "valor estimado" ou "valor
  disponibilizado"` no documento de avaliação.
- **Sistemas:** `dias_restantes` passou de string para inteiro (`11051`);
  `set_dias` agora aceita inteiro; criada `formatar_dias()` para o HUD.
- **Sistemas:** unificado o dinheiro em `store.dinheiro`; `gastar` não deixa o
  saldo negativo; `texto_dinheiro()` formata como "¥ 300.000".

### 10/11/2026

- **Sistemas:** criado o label `teste_psicologico`, que percorre as 10 perguntas
  e soma os pesos em `teste_sim`, `teste_nao` e `teste_nenhum`.
- **Sistemas:** criado o label `mostrar_laudo`, que busca o laudo pelo perfil
  do jogador e exibe na tela.
- **UI:** criada a tela de teste (`tela_teste.rpy`) com uma pergunta por vez e
  3 botões (Sim / Não / Nenhum dos dois).
- **UI:** criada a tela de laudo (`tela_laudo.rpy`) com fundo escuro, título e
  texto centralizados, avançando com clique.

### 09/11/2026

- **UI:** criada a tela de transição de capítulo (`tela_capitulo.rpy`) com fundo
  preto, "Capítulo X", título e contador de dias.
- **UI:** criado o HUD mínimo (`tela_hud.rpy`) com hora e dinheiro no canto
  inferior direito.
- **Cap. I:** adicionada a chamada `call screen tela_capitulo(1, "Kusunoki")`
  no início do capítulo.

### 08/11/2026

- **Cap. I:** implementadas as cenas iniciais — memórias de infância, a
  promessa com Himeno no festival e a noite do dinheiro.
- **Cap. I:** implementada a chegada de Miyagi ao apartamento e a explicação
  sobre o sistema de observadores.
- **Cap. I:** implementada a cena da lista de desejos e a discussão com Miyagi
  sobre o reencontro com Himeno.
- **Assets:** adicionados os primeiros cenários do Cap. I (apartamento, rua
  vazia, mercado, festival de verão, frente do apartamento).

### 07/11/2026

- **Cap. I:** implementada a cena da ligação para Akihiko, com as duas opções
  ("Ela está certa…" e "Ela está errada…").
- **Cap. I:** implementada a cena do jantar com Miyagi e o monólogo sobre o
  futuro que ele perdeu.
- **Cap. I:** implementada a cena dos fogos de artifício, com
  `movie_cutscene` para o vídeo.
- **Cap. I:** implementada a cena do metrô, com o choro silencioso de Kusunoki
  e a Miyagi fingindo que não percebe.

### 06/11/2026

- **Estrutura:** criado o esqueleto do projeto Ren'Py com as pastas `cenas`,
  `config`, `core`, `sistemas`, `ui`, `images`, `audio`, `fonts`, `movies`.
- **Estrutura:** criados os arquivos de configuração iniciais
  (`config_geral.rpy`, `config_jogo.rpy`, `config_audio.rpy`).
- **Estrutura:** criados os arquivos de variáveis (`core/variaveis.rpy`),
  personagens (`core/personagens.rpy`) e imagens (`core/imagens.rpy`).
- **Roteiro:** começado o esqueleto do prólogo em `cenas/intro.rpy`.

### 05/11/2026

- **Prólogo:** implementada a cena da aula — a pergunta da professora sobre o
  valor da vida, a resposta da aluna e o pensamento sombrio de Kusunoki.
- **Prólogo:** implementada a passagem de 10 anos e a vida atual de Kusunoki
  (apartamento, mensagem do chefe, venda das coleções).
- **Prólogo:** implementada a cena da livraria, com o velho balconista
  mencionando a loja que compra tempo de vida.

### 04/11/2026

- **Prólogo:** implementada a cena da loja de jogos, com o atendente
  mencionando a mesma loja.
- **Prólogo:** implementada a cena da empresa no quarto andar — a recepção, a
  espera no banco e a lembrança da pergunta da professora.
- **Prólogo:** implementada a cena da avaliação — o documento com "Valor
  estimado: ¥ 300.000", o cálculo dos 24 milhões e a pergunta "Por que o valor
  é tão baixo?".

### 03/11/2026

- **Projeto:** configurado o projeto base no Ren'Py (resolução 1920×1080,
  fonte padrão, tela de diálogo, tela de escolhas).
- **Personagens:** definidos os `Character()` de Kusunoki, Miyagi, Himeno,
  Akihiko, Velho da livraria e Atendente da empresa.
- **Roteiro:** escrito o esqueleto do prólogo e do Cap. I no papel, com as
  cenas principais e os pontos de escolha.

### 02/11/2026

- **Roteiro:** escrito o roteiro do Cap. I — memórias de infância, a promessa
  com Himeno, a noite do dinheiro, a chegada de Miyagi, o teste psicológico,
  a lista de desejos, a ligação para Akihiko, o futuro perdido, os fogos, a
  cápsula do tempo e o metrô.
- **Roteiro:** definidas as três opções de reação ao futuro perdido e as duas
  opções da ligação para Akihiko.
- **Roteiro:** definido o laudo "Buscar o que não tem resposta" e as 10
  perguntas do teste psicológico.

### 01/11/2026

- **Roteiro:** escrito o roteiro do prólogo — a aula, a venda das coleções, a
  livraria, a loja de jogos, a empresa no quarto andar e a avaliação da
  expectativa de vida.
- **Roteiro:** definido o gancho do prólogo (a pergunta da professora sobre o
  valor da vida) e o contraste com a resposta da empresa.

### 31/10/2026

- **Roteiro:** definidos os nomes e as personalidades de Kusunoki, Miyagi,
  Himeno e Akihiko.
- **Roteiro:** definida a estrutura em 4 capítulos (Kusunoki, Akihiko, Himeno,
  Miyagi) e os dois finais (O sacrifício / A vida que continua).
- **Roteiro:** definido o contador de dias como elemento narrativo e de
  interface.

### 30/10/2026

- **Projeto:** criada a estrutura inicial de pastas do Ren'Py (`game/cenas`,
  `game/core`, `game/ui`, `game/sistemas`, `game/images`, `game/audio`).
- **Projeto:** criados os arquivos base (`script.rpy`, `options.rpy`,
  `screens.rpy`, `gui.rpy`).
- **Assets:** adicionados os primeiros cenários de teste (apartamento, rua
  vazia) para validar o fluxo de cenas.

### 29/10/2026

- **Roteiro:** concluído o esqueleto do Cap. I no documento, com as cenas
  principais e os pontos de escolha.
- **Sistemas:** começado o desenho do contador de dias e do dinheiro (ainda
  sem implementação, só a ideia de como ia funcionar).

### 28/10/2026

- **Roteiro:** começado o esqueleto do prólogo no documento, com a sequência
  de cenas (aula → vida atual → livraria → loja de jogos → empresa →
  avaliação).
- **Personagens:** definidos os nomes provisórios dos personagens principais.

### 27/10/2026

- **Projeto:** definida a resolução do jogo (1920×1080) e a fonte padrão.
- **Projeto:** configurado o `config.name` e o `build.name`.

### 26/10/2026

- **Projeto:** início do desenvolvimento prático. Criado o repositório no
  GitHub e definida a divisão de trabalho (Kenzo no roteiro, Anthony na
  interface e sistemas, Yuri na programação do roteiro e dos sistemas de
  tempo/dinheiro/teste).
- **Projeto:** definido o prazo de entrega da versão Gold: 27/11/2026.

---

## [Beta 1.0.0] — 23/10/2026

- **Prólogo:** versão jogável do prólogo em `cenas/intro.rpy`.
- **Cap. I:** versão inicial do Capítulo I em `cenas/cap1_kusunoki.rpy`.
- **Sistemas:** esqueleto do sistema de tempo (dias como string), do dinheiro
  e do teste psicológico.
- **UI:** telas padrão do Ren'Py (menu principal, diálogo, escolhas).
- **Assets:** primeiros cenários e músicas do prólogo e do Cap. I.

---

## Notas

- **Dias sem entrada:** finais de semana e feriados não aparecem aqui.
- **Versão Beta 1.0.0:** é a versão que existia antes de começar a reta final
  para a Gold. A partir de 26/10/2026, o projeto entrou em modo de
  desenvolvimento da Gold.
- **O que ainda falta para a Gold:**
  - Continuação do Cap. III (Himeno) implementada.
  - Dois finais implementados.
  - Assets definitivos (cenários, músicas, sons, vídeos, fontes) nas pastas.
  - New Game Plus (rollback e salvamentos manuais).
  - Lint e playthrough dos dois finais.
