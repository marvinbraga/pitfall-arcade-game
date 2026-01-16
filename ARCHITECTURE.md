# Arquitetura do Projeto: Pitfall! (Python + Pygame)

## 1. Estrutura de Diretórios Proposta

```text
/
├── assets/
│   ├── images/      # Spritesheets e imagens estáticas
│   ├── sounds/      # Efeitos sonoros
│   └── fonts/       # Fontes estilo pixel art/Atari
├── src/
│   ├── __init__.py
│   ├── constants.py # Constantes globais (tamanho da tela, cores, física)
│   ├── main.py      # Ponto de entrada
│   ├── game.py      # Classe principal do jogo (Game Loop)
│   ├── entities/    # Entidades do jogo
│   │   ├── __init__.py
│   │   ├── player.py       # Classe Harry
│   │   ├── enemy.py        # Classes para inimigos (Cobra, Escorpião)
│   │   └── obstacle.py     # Troncos, Fogo, Buracos
│   ├── world/
│   │   ├── __init__.py
│   │   ├── screen.py       # Gerencia uma única "tela" (room)
│   │   └── map_data.py     # Definição das 255 telas (ou algoritmo gerador)
│   └── utils/
│       ├── __init__.py
│       ├── asset_loader.py # Carregamento e cache de recursos
│       └── timer.py        # Utilitário para o timer de 20 min
├── tests/           # Testes unitários
├── requirements.txt
└── README.md
```

## 2. Padrões de Design

*   **Game Loop Padrão:** Input -> Update -> Draw.
*   **State Machine (Máquina de Estados):** Para gerenciar os estados do jogo (MENU, PLAYING, GAMEOVER).
*   **Entity Component System (Simplificado):** Uso de herança da classe `pygame.sprite.Sprite` para gerenciar atualizações e renderização de objetos.

## 3. Principais Classes e Módulos

### `src/constants.py`
Define resoluções (upscaled para monitores modernos, mantendo aspect ratio), cores da paleta Atari, gravidade, velocidade do player.

### `src/game.py` -> `class Game`
*   Inicializa o Pygame.
*   Contém o loop principal (`run()`).
*   Gerencia a troca de estados.
*   Mantém o `Clock` para controlar o FPS (60 FPS).

### `src/entities/player.py` -> `class Harry(pygame.sprite.Sprite)`
*   **Atributos:** `position`, `velocity`, `state` (IDLE, RUNNING, JUMPING, CLIMBING, SWINGING).
*   **Métodos:** `update(dt)`, `jump()`, `move()`, `climb()`, `handle_input()`.
*   **Física:** Implementação de gravidade simples e colisão retangular (AABB).

### `src/world/screen.py` -> `class Screen`
Representa uma das telas do jogo.
*   Carrega o layout do chão (chão simples, buraco, água).
*   Gerencia listas de `SpriteGroups` específicos daquela tela (inimigos locais, tesouros).
*   Método `render(surface)` para desenhar o cenário estático.

### `src/world/map_data.py`
Como o Pitfall original usa um polinômio gerador para criar as 255 telas com poucos bytes, podemos:
1.  Implementar uma versão simplificada do algoritmo original (recomendado para autenticidade).
2.  Ou ter uma lista de dicionários definindo cada tela manualmente se quisermos personalizar.
*Decisão:* Implementaremos uma estrutura de dados que define: `tipo_chão`, `tipo_parede_subsolo`, `objetos_lista`.

## 4. Fluxo de Dados

1.  **Input:** `main.py` captura eventos de teclado.
2.  **Player:** Processa input e atualiza posição/estado. Checa colisões com o mundo ("chão") e objetos.
3.  **World:** Verifica se o player saiu das bordas da tela. Se sim, carrega a próxima tela (`screen_id + 1` ou `-1`).
4.  **Render:**
    *   Desenha Background.
    *   Desenha Mundo (Chão/Paredes).
    *   Desenha Entidades (Harry, Inimigos, Tesouros).
    *   Desenha UI (HUD: Pontos, Tempo, Vidas).
    *   `pygame.display.flip()`.
