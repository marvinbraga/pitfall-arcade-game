# Documentação de Design do Jogo: Pitfall! (Estilo Atari 2600)

## 1. Visão Geral
**Pitfall!** é um jogo de plataforma side-scrolling lançado originalmente pela Activision para o Atari 2600 em 1982, criado por David Crane. O jogador controla **Pitfall Harry**, um explorador que corre por uma selva perigosa em busca de tesouros.

## 2. Objetivo
O objetivo principal é coletar todos os **32 tesouros** espalhados pela selva dentro de um limite de tempo de **20 minutos**.
*   Se o tempo acabar, o jogo termina.
*   Se o jogador perder todas as 3 vidas, o jogo termina.
*   A pontuação perfeita é de **114.000 pontos** (conseguindo todos os tesouros sem perder pontos e sem morrer).

## 3. Resolução e Visual
*   **Resolução Original (Atari 2600):** Aprox. 160x192 pixels.
*   **Estilo Visual:** Pixel art simples e colorido.
    *   **Topo:** Placar, Tempo e Vidas.
    *   **Meio:** A selva (árvores ao fundo), o chão e os obstáculos.
    *   **Baixo:** O subsolo (túnel subterrâneo).
*   **Paleta de Cores:** Cores vibrantes (verde para a selva, marrom para troncos/chão, azul para água).

## 4. Controles
O jogo utiliza um joystick simples de 4 direções e 1 botão de ação.

*   **Esquerda / Direita:** Move Harry horizontalmente.
*   **Cima / Baixo:** Sobe e desce escadas.
*   **Botão de Ação:** Pular.

## 5. Mecânicas de Jogo

### 5.1. O Mapa
*   O mundo é circular, composto por **255 telas** conectadas horizontalmente.
*   Ao sair pela esquerda da tela 255, você volta para a tela 1 (e vice-versa).

### 5.2. Sistema de Atalhos (Subsolo)
*   Existem túneis subterrâneos acessíveis por escadas ou buracos que se abrem.
*   O subsolo permite avançar 3 telas de uma vez para cada 1 tela percorrida no subsolo.
*   **Risco:** O subsolo contém escorpiões e paredes de tijolos que bloqueiam o caminho.

### 5.3. Pontuação
*   **Começa com:** 2.000 pontos.
*   **Tesouros:**
    *   Saco de Dinheiro: 2.000 pontos
    *   Barra de Prata: 3.000 pontos
    *   Barra de Ouro: 4.000 pontos
    *   Anel de Diamante: 5.000 pontos
*   **Penalidades:**
    *   Cair em um buraco: -100 pontos.
    *   Tocar em um tronco rolando: Perde pontos (variável dependendo do tempo de contato) - geralmente penaliza score mas não mata.

### 5.4. Obstáculos e Perigos
Os perigos podem matar Harry (perde uma vida) ou apenas reduzir a pontuação.

**Mortais (Perde Vida):**
1.  **Buracos (Poços):** Se ficarem abertos e Harry cair sem chão embaixo.
2.  **Areia Movediça / Piche:** Afunda lentamente; morre se afundar completamente.
3.  **Crocodilos:** Aparecem em lagoas. Devem ser evitados ou usados como plataforma (pular na cabeça quando a boca está fechada).
4.  **Cobras:** Ficam paradas no chão.
5.  **Escorpiões:** Apenas no subsolo, patrulham de um lado para o outro.
6.  **Fogueiras:** Fogo estático no chão.

**Não Mortais (Perde Pontos):**
1.  **Troncos Rolando:** Rolam da direita para a esquerda. Tropeçar neles tira pontos.

### 5.5. Itens de Ajuda
*   **Cipó (Liana):** Usado para balançar sobre poços largos, areia movediça ou lagoas de crocodilos. O jogador deve pular para agarrar e pular para soltar.

## 6. Estrutura das Fases (Telas)
Não há "fases" distintas, mas sim uma sequência contínua de telas.
Tipos de tela comuns:
*   **Floresta Simples:** Apenas árvores e troncos rolando.
*   **Lagoa:** Com ou sem crocodilos. Pode ter cipó.
*   **Poço de Piche / Areia Movediça:** Com ou sem cipó.
*   **Paredes:** Bloqueiam o caminho no subsolo.
*   **Buracos:** Abrem e fecham temporariamente no chão.

## 7. Referências Técnicas para Implementação
*   **Velocidade:** O jogo é rápido. A movimentação deve ser fluida.
*   **Colisão:** Pixel-perfect ou hitbox retangular ajustada é essencial, especialmente para pular sobre crocodilos e troncos.
*   **Física de Pulo:** Arco fixo, sem controle aéreo (típico da época).
*   **Timer:** Implementar um contador regressivo de 20:00 minutos real-time.

---
**Nota:** Esta documentação serve como base para o planejamento da arquitetura do clone/remake do jogo.
