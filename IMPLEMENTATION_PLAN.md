# Plano de Implementação: Pitfall! Clone (POO & Design Patterns)

Este plano refina o desenvolvimento em fases incrementais, focando estritamente em **Clean Code** e na aplicação de **Design Patterns** (Strategy, Factory Method, Observer, Builder) para garantir extensibilidade e manutenibilidade.

## Fase 1: Setup, Clean Architecture e Game Loop
**Objetivo:** Estabelecer a infraestrutura do projeto com foco em código limpo e separação de responsabilidades.
1.  [x] Configurar ambiente (`python 3.13`, `pygame-ce`) e estrutura de diretórios.
2.  [x] **Pattern - Singleton (ou Service Locator):** Criar gerenciadores globais (AssetManager, SoundManager) garantindo instância única.
3.  [x] **Game Loop:** Implementar a classe `Game` encapsulando o loop principal (Input -> Update -> Render), separando lógica de apresentação da lógica de simulação.
4.  [x] **Clean Code:** Definir interfaces/classes base abstratas (`Entity`, `Updatable`, `Renderable`) para garantir polimorfismo desde o início.

## Fase 2: O Protagonista e o Padrão Strategy
**Objetivo:** Implementar a movimentação de Harry utilizando o padrão **Strategy** para evitar condicionais gigantes (`if jumping... elif running...`).
1.  [x] Criar classe `Player` (Harry).
2.  [x] **Pattern - Strategy (Movement):** Criar interface `MovementStrategy` e implementações concretas:
    *   `RunStrategy`: Lógica de movimento horizontal.
    *   `JumpStrategy`: Lógica de arco de pulo e gravidade.
    *   `ClimbStrategy`: Lógica de subir escadas.
    *   `StandStrategy`: Estado parado.
3.  [x] O `Player` delega o cálculo de posição para a estratégia ativa.
4.  [x] Implementar colisão básica com o chão para testar as estratégias.

## Fase 3: Construção de Mundo com Builder
**Objetivo:** Gerar as telas do jogo de forma flexível e legível.
1.  [x] **Pattern - Builder:** Criar `ScreenBuilder` para encapsular a complexidade da criação de uma tela (`Screen`).
    *   `ScreenBuilder.reset()`
    *   `ScreenBuilder.with_terrain(type)`
    *   `ScreenBuilder.add_wall(position)`
    *   `ScreenBuilder.add_pit(properties)`
    *   `ScreenBuilder.build() -> Screen`
2.  [x] Implementar estrutura de dados do mapa (Data Object) que alimenta o Director do Builder.
3.  [x] Implementar lógica de transição de telas (Gerenciador de Cenário).

## Fase 4: Fábrica de Obstáculos e Perigos
**Objetivo:** Popular o mundo com perigos estáticos de forma desacoplada.
1.  [x] **Pattern - Factory Method:** Criar `HazardFactory` (classe abstrata) e fábricas concretas (e.g., `StaticHazardFactory`).
    *   Método `create_hazard(type, position)` retorna instâncias de `Lake`, `TarPit`, `Fire`.
2.  [x] **Clean Code:** Garantir que todos os perigos herdem de uma classe base comum e implementem `on_collision(player)` para aplicar efeitos (morte ou penalidade).
3.  [x] Integrar a `HazardFactory` no `ScreenBuilder` da Fase 3.
4.  [x] Implementar sistema de "Vidas" no Player.

## Fase 5: Entidades Dinâmicas e Comportamentos (Factory + Strategy)
**Objetivo:** Adicionar inimigos com comportamentos variados.
1.  [x] **Pattern - Factory Method:** Extender o sistema de fábricas para `EnemyFactory`.
    *   Cria `Scorpion`, `Cobra`, `RollingLog`, `Crocodile`.
2.  [x] **Pattern - Strategy (AI):** Definir comportamentos de inimigos como estratégias injetáveis:
    *   `PatrolBehavior`: Vai e volta (Escorpião).
    *   `RollingBehavior`: Move-se em uma direção constante (Tronco).
    *   `StaticThreatBehavior`: Fica parado (Cobra).
    *   `PeriodicStateBehavior`: Abre e fecha boca (Crocodilo).
3.  [x] **Desafio (Cipó):** Implementar o Cipó como uma entidade física com `PendulumMovementStrategy`.

## Fase 6: Eventos e UI com Observer
**Objetivo:** Desacoplar a lógica do jogo da interface do usuário (HUD) e do sistema de som.
1.  [x] **Pattern - Observer:** Implementar sistema de eventos.
    *   **Subject:** `GameEvents` (ou o próprio `Player`).
    *   **Observers:** `ScoreBoard` (HUD), `SoundSystem`, `GameStats`.
2.  [x] Disparar notificações (`notify()`) para eventos como: `PLAYER_DIED`, `TREASURE_COLLECTED`, `TIME_TICK`.
3.  [x] Criar classe `Treasure` e integrá-la ao sistema de colisão para disparar o evento de coleta.
4.  [x] O HUD atualiza Pontos e Tempo automaticamente ao receber as notificações, sem que o Player conheça o HUD.

## Fase 7: Polimento e Visual
**Objetivo:** Refinamento visual mantendo a arquitetura limpa.
1.  [x] Substituir primitivas gráficas (retângulos) por Sprites carregados via `AssetManager` (Placeholder Rects used).
2.  [x] Adicionar animações dentro das classes de Entidade (pode usar um componente `Animator` simples).
3.  [x] Implementar Tela de Título e Game Over (Estados do Jogo gerenciados por uma State Machine simples no `Game`).

## Fase 8: Testes e Refatoração
**Objetivo:** Garantir qualidade e adesão aos padrões.
1.  [x] Criar testes unitários para os Builders e Factories.
2.  [x] Verificar se não há "God Classes" (Classes Deus) e aplicar refatoração se necessário.
3.  [x] Ajustar constantes de física (Strategy de movimento) para "game feel" autêntico.