# Days Remaining (残り日数)

Visual novel narrativa e psicológica feita em Ren'Py, como projeto da disciplina de Desenvolvimento de Jogos do curso de Engenharia de Software da UNISATC (Criciúma, SC).

**Versão em desenvolvimento:** Gold
**Prazo de entrega:** 27/11/2026
**Estado atual:** Prólogo e Capítulo I implementados; Capítulo II com sistemas integrados; Capítulo III em implementação com o roteiro fornecido. O Capítulo IV foi removido do escopo. Os finais ainda estão pendentes.

## Sobre o jogo

Kusunoki é um jovem de 20 anos que vende trinta anos de sua expectativa de vida em troca de dinheiro e passa a ter apenas três meses restantes. A partir dessa decisão, Miyagi, uma observadora vinculada à empresa que realizou a transação, passa a acompanhá-lo durante esse período.

A narrativa é organizada em três capítulos, centrados na história de Kusunoki e em suas relações com Akihiko e Himeno. O jogo aborda a passagem do tempo, a necessidade de reconhecimento, a solidão, a responsabilidade pelas próprias escolhas e a possibilidade de construir vínculos mesmo quando o futuro parece limitado.

O valor monetário atribuído pela empresa à expectativa de vida é um mecanismo ficcional de avaliação social. Ele representa os critérios limitados e arbitrários da instituição, não uma medida objetiva do valor intrínseco de uma pessoa. Essa distinção é essencial para que a crítica do jogo não seja confundida com a visão de mundo da empresa.

## Equipe e responsabilidades

| Integrante | Função | O que faz |
|---|---|---|
| **Kenzo Hara** | Game design e roteiro | Cria a história, os diálogos, as escolhas e as regras do jogo. Define como cada cena deve acontecer. |
| **Anthony Borges** | Programação (interface e sistemas) | Cuida da parte visual do jogo: menu, tela de diálogo, escolhas, opções e configurações, além das telas de HUD, capítulo e laudo. |
| **Yuri Machado** | Programação (roteiro e sistemas) | Transforma o roteiro do Kenzo em cenas jogáveis. Cuida da sequência dos diálogos, dos capítulos e das escolhas da história. Também implementa o funcionamento do dinheiro, da hora, dos dias restantes, do teste psicológico e do laudo. |

**Imagens, músicas e vídeos:** quem importar o arquivo para o projeto é responsável por registrar a origem dele na seção de créditos.

## Estado atual do desenvolvimento

### O que já está pronto

- **Prólogo** (`game/cenas/intro.rpy`) — da aula até a avaliação da expectativa de vida. Inclui a venda de 30 anos por ¥300.000 e o contador indo para 90 dias.
- **Capítulo I — Kusunoki** (`game/cenas/cap1_kusunoki.rpy`) — memórias de infância, a noite do dinheiro, a chegada de Miyagi, o teste psicológico (10 perguntas), o laudo "Buscar o que não tem resposta", a lista de desejos, a ligação para Akihiko, o futuro que ele perdeu (com 3 opções de reação), os fogos, a cápsula do tempo e o metrô. Termina em 80 dias.
- **Capítulo II — Akihiko** (`game/cenas/cap2_akihiko.rpy`) — abertura com escolha entre quatro estilos musicais, teste com 12 palavras sorteadas de um conjunto de 20, laudo "Preso ao Pessimismo", reencontro com Akihiko, explosão do copo e escolha de por que reencontrá-lo. Termina em 60 dias.
- **Capítulo III — Himeno** (`game/cenas/cap3_himeno.rpy`) — implementado até o trecho fornecido: reencontro, preparação para o jantar, conversa no restaurante e carta de Himeno.
- **Sistemas implementados:**
  - Teste psicológico (10 perguntas, 3 alternativas, soma de pesos, laudo).
  - Seleção de palavras (Cap. II, 12 palavras por sessão, laudo "Preso ao Pessimismo").
  - Laudo em tela própria (fundo escuro, título e texto centralizados).
  - Contador de dias restantes (inteiro, formatado como "X dias").
  - Dinheiro (ganhar, gastar, formatar como "¥ 300.000").
  - HUD com hora e dinheiro.
  - Tela de transição de capítulo.

### O que falta para a Gold

- **Continuação do Capítulo III — Himeno** — concluir as cenas que ainda não foram fornecidas no roteiro.
- **Dois finais** (`game/cenas/finais.rpy`) — "O sacrifício" e "A vida que continua", conforme o roteiro oficial.
- **New Game Plus** — o GDD prevê liberação de rollback e salvamentos manuais no NG+; implementar caso de tempo.
- **Testes finais** — lint, playthrough dos capítulos e finais, revisão de continuidade de datas e idades, conferência de licenças de áudio.

## Sistemas implementados

### Teste psicológico (Cap. I)

Miyagi apresenta 10 perguntas com três respostas possíveis: **Sim**, **Não** e **Nenhum dos dois**. As respostas são agrupadas em três perfis narrativos e comparadas pela proporção de pontos possíveis de cada perfil; respostas neutras não pontuam e empates seguem uma prioridade fixa. Assim, o resultado é determinístico e não depende de sorte.

> **Importante:** o teste é um recurso ficcional de interação e reflexão. Não é um instrumento clínico e não produz diagnósticos reais.

### Seleção de palavras (Cap. II)

Miyagi apresenta 12 palavras sorteadas de um conjunto de 20 para que o jogador selecione as que melhor representam o estado atual de Kusunoki. As escolhas são pontuadas; por enquanto, o único laudo disponível para esse teste é **"Preso ao Pessimismo"**.

### Contador de dias e dinheiro

O contador de dias restantes é um elemento narrativo e de interface. Ele aparece nas transições de capítulo e nas cenas em que a passagem do tempo tem relevância. O dinheiro é exibido no HUD junto com o horário interno.

## Como abrir o jogo

1. Instale o Ren'Py pelo site oficial: https://www.renpy.org
2. Baixe este projeto do GitHub.
3. No Ren'Py, escolha a opção de adicionar um projeto existente e selecione a pasta `days_remaining`.
4. Clique em iniciar o projeto.
