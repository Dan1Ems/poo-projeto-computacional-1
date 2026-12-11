# Diagrama de Classes

O diagrama abaixo representa as principais classes do projeto e seus relacionamentos, de acordo com a implementação disponível no repositório.

``` mermaid
classDiagram

    class Vector2 {
        +float x
        +float y
        +float thresh
        +__init__(x, y)
        +__add__(other)
        +__sub__(other)
        +__neg__()
        +__mul__(scalar)
        +__div__(scalar)
        +__truediv__(scalar)
        +__eq__(other)
        +magnitudeSquared()
        +magnitude()
        +copy()
        +asTuple()
        +asInt()
        +__str__()
    }

    class Node {
        +Vector2 position
        +dict neighbors
        +__init__(x, y)
        +render(screen)
    }

    class NodeGroup {
        +list nodeList
        +__init__()
        +setupTestNodes()
        +render(screen)
    }

    class Pacman {
        +int name
        +dict directions
        +int direction
        +float speed
        +int radius
        +color color
        +Node node
        +Vector2 position
        +Node target
        +__init__(node)
        +setPosition()
        +update(dt)
        +validDirection(direction)
        +getNewTarget(direction)
        +getValidKey()
        +render(screen)
        +overshotTarget()
        +reverseDirection()
        +oppositeDirection(direction)
    }

    class GameController {
        +Surface screen
        +Surface background
        +Clock clock
        +int score
        +int high_score
        +Font font
        +NodeGroup nodes
        +Pacman pacman
        +PelletGroup pellets
        +__init__()
        +setBackground()
        +startGame()
        +update()
        +checkEvents()
        +checkPelletEvents()
        +addScore(points)
        +render()
    }

    class PelletGroup {
        +list pelletList
        +int numEaten
        +__init__(filename)
        +update(dt)
        +render(screen)
    }

    class Pellet {
        +Vector2 position
        +int radius
        +render(screen)
    }

    Node --> Vector2 : possui posição
    NodeGroup "1" o-- "*" Node : organiza
    Node "1" --> "*" Node : conecta-se

    Pacman --> Node : posição atual
    Pacman --> Node : destino
    Pacman --> Vector2 : posição e direções

    GameController --> NodeGroup : gerencia
    GameController --> Pacman : gerencia
    GameController --> PelletGroup : gerencia

    PelletGroup "1" o-- "*" Pellet : contém
    Pellet --> Vector2 : possui posição
```

## Descrição dos relacionamentos
### Vector2

A classe Vector2, implementada em vector.py, representa um vetor bidimensional e é utilizada para realizar operações matemáticas relacionadas a posições e direções no jogo.

Seus principais atributos são:

x: coordenada horizontal.
y: coordenada vertical.
thresh: margem de tolerância utilizada na comparação entre vetores.

A classe disponibiliza operações matemáticas, cálculo de magnitude, cópia de vetores e conversão de coordenadas.

É utilizada principalmente pelas classes Node e Pacman.

### Node

A classe Node, implementada em nodes.py, representa um ponto de conexão do labirinto.

Cada nó possui:

Uma posição representada por Vector2;
Um dicionário chamado neighbors;
Referências para os nós vizinhos.

O dicionário neighbors utiliza as direções UP, DOWN, LEFT e RIGHT para identificar as conexões existentes.

Sua estrutura pode ser representada da seguinte maneira:

``` text
Node
 ├── position → Vector2
 └── neighbors
       ├── UP → Node
       ├── DOWN → Node
       ├── LEFT → Node
       └── RIGHT → Node
```

O método render(screen) é responsável por desenhar o nó e suas conexões na tela.

### NodeGroup

A classe NodeGroup, também implementada em nodes.py, é responsável por organizar os nós que compõem o mapa.

Ela mantém uma lista chamada:

python
nodeList


Essa lista armazena os objetos Node utilizados na construção do labirinto.

A classe também possui métodos para configurar nós de teste e realizar a renderização dos elementos.

O relacionamento entre NodeGroup e Node é representado por agregação, pois um grupo organiza diversos nós.

### Pacman

A classe Pacman, implementada em pacman.py, representa o personagem controlado pelo jogador.

Ela mantém referências para dois objetos Node:

node: representa o nó em que o personagem está atualmente.
target: representa o próximo nó de destino.

Também utiliza objetos Vector2 para representar sua posição e suas direções de movimentação.

Entre suas principais responsabilidades estão:

Atualizar a posição do personagem;
Identificar as teclas pressionadas;
Verificar direções disponíveis;
Determinar o próximo nó de destino;
Controlar a movimentação entre os nós;
Desenhar o personagem na tela.

A movimentação é realizada considerando as conexões existentes entre os nós do labirinto.

### PelletGroup

A classe PelletGroup é utilizada pelo controlador para organizar os pellets presentes no labirinto.

O objeto é armazenado no atributo:

python
pellets


Conforme as referências existentes em run.py, essa classe disponibiliza operações de atualização e renderização, além de manter uma lista de pellets e a quantidade de elementos consumidos.

Nota: a implementação de PelletGroup não está disponível na listagem de arquivos do repositório consultado. Sua representação no diagrama considera as referências feitas pelo controlador.

### Pellet

A classe Pellet representa um elemento coletável pelo personagem.

Ela aparece como parte da estrutura conceitual de PelletGroup, que mantém uma coleção desses elementos.

Sua representação no diagrama é baseada na organização esperada dos objetos coletáveis, não em uma implementação diretamente verificável no repositório.

### GameController

A classe GameController, implementada em run.py, é responsável por coordenar o funcionamento geral do jogo.

Ela mantém referências para os principais objetos do sistema:

``` text
GameController
    │
    ├── NodeGroup
    │      └── Nodes
    │
    ├── Pacman
    │
    └── PelletGroup
           └── Pellets
```

Além disso, possui atributos relacionados à janela, ao background, ao relógio e à pontuação.

Suas principais responsabilidades são:

Inicializar o Pygame;
Configurar a janela do jogo;
Criar o background;
Inicializar os objetos do jogo;
Atualizar os elementos durante a execução;
Verificar eventos;
Detectar o consumo de pellets;
Atualizar a pontuação e o recorde;
Realizar a renderização.

A classe também utiliza as funções load_high_score() e save_high_score(), importadas do módulo score.py, para carregar e armazenar o recorde do jogador.

## Arquivos auxiliares

Além das classes apresentadas, o projeto possui outros arquivos importantes:

constants.py: armazena constantes utilizadas pelas classes, como direções, cores e dimensões.
run.py: contém a classe GameController e também é responsável por iniciar a execução da aplicação.
score.py: módulo referenciado pelo controlador para carregar e salvar o recorde.
pellets.py: módulo referenciado pelo controlador para disponibilizar a organização e o gerenciamento dos pellets.
Visão simplificada

A arquitetura principal do projeto pode ser compreendida da seguinte maneira:

``` text
                    ┌─────────────┐
                    │   Vector2   │
                    │             │
                    │   x, y      │
                    └──────┬──────┘
                           │
                  ┌────────┴────────┐
                  │                 │
                  ▼                 ▼
           ┌─────────────┐   ┌─────────────┐
           │    Node     │   │   Pacman    │
           │             │   │             │
           │ position    │   │ position    │
           │ neighbors   │   │ node        │
           └──────┬──────┘   │ target      │
                  │          └──────┬──────┘
                  │                 │
                  ▼                 │
           ┌─────────────┐          │
           │  NodeGroup  │          │
           │             │          │
           │  nodeList   │          │
           └──────┬──────┘          │
                  │                 │
                  │                 │
                  │          ┌──────┴──────┐
                  │          │             │
                  │          │ PelletGroup │
                  │          │             │
                  │          │ pelletList  │
                  │          └─────────────┘
                  │                 │
                  └────────┬────────┘
                           │
                           ▼
                  ┌────────────────┐
                  │ GameController │
                  │                │
                  │ screen         │
                  │ background     │
                  │ clock          │
                  │ score          │
                  │ high_score     │
                  └────────────────┘
```
## Observação

O diagrama foi elaborado considerando as classes e os relacionamentos identificados nos arquivos disponíveis do projeto.

Os módulos constants.py, score.py e pellets.py também participam da arquitetura, mas possuem finalidades auxiliares ou complementares.

Dessa forma, o diagrama concentra-se nas principais classes responsáveis pela representação dos elementos do jogo, pela movimentação do personagem e pelo gerenciamento da aplicação.