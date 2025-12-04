# Explota las Bolas -- README

## Descripción del Juego

"Explota las Bolas" es un minijuego desarrollado en Python utilizando la
librería Tkinter.\
El objetivo es explotar todas las bolas que aparecen en pantalla antes
de que desaparezcan.\
El juego incluye niveles con dificultad progresiva, bolas trampa y un
temporizador en tiempo real.

## Características Principales

### Menú inicial

Incluye un título principal y botones para iniciar el juego o salir.

### Control de niveles

Cada nivel define parámetros como:

-   Cantidad total de bolas\
-   Tiempo que cada bola permanece en pantalla\
-   Número de bolas que aparecen en cada ciclo\
-   Intervalo de aparición\
-   Multiplicador de bolas trampa

### Tipos de Bolas

-   Verdes: bolas normales\
-   Rojas: bolas trampa que incrementan la dificultad agregando más
    bolas al contador

### Lógica del Juego

-   Las bolas aparecen en posiciones aleatorias dentro del canvas.\
-   Si no se explotan a tiempo, desaparecen y pueden generar nuevas
    bolas.\
-   El jugador avanza al siguiente nivel solo cuando la cantidad de
    bolas restantes llega a cero.

## Dependencias

Este proyecto no requiere librerías externas.\
Solo se necesita:

-   Python 3.x\
-   Tkinter (incluido por defecto con Python en la mayoría de
    distribuciones)

## Cómo Ejecutar el Juego

1.  Asegúrate de tener Python instalado.
2.  Guarda el código del juego en un archivo, por ejemplo:\
    **juego_bolas.py**
3.  Ejecuta el programa desde una terminal con:

``` bash
python juego_bolas.py
```

## Estructura del Código

### 1. Configuración de Niveles

Se definen parámetros como tiempo de vida de las bolas, cantidad de
apariciones, multiplicador de bolas rojas, etc.

### 2. Clase `JuegoPunteria`

Contiene la lógica completa del juego:

-   Construcción de la interfaz gráfica\
-   Control del menú inicial\
-   Temporizador\
-   Gestión de aparición y eliminación de bolas\
-   Control del avance entre niveles\
-   Comportamiento de bolas normales y bolas trampa

### 3. Funciones Principales

-   `iniciar_juego()`\
    Muestra la interfaz principal del juego y oculta el menú.

-   `iniciar_nivel()`\
    Inicializa un nivel, restablece el estado y comienza los hilos del
    temporizador y el generador de bolas.

-   `control_bolas()`\
    Controla la aparición de nuevas bolas basándose en la configuración
    del nivel.

-   `crear_bola()`\
    Genera gráficamente una bola y asigna su comportamiento.

-   `explotar_bola()`\
    Maneja la acción del jugador al hacer clic sobre una bola.

-   `desaparecer_bola()`\
    Elimina una bola que no fue explotada.

-   `siguiente_nivel()`\
    Avanza al siguiente nivel o muestra un mensaje final si todos los
    niveles fueron completados.

## Objetivo del Juego

Explotar todas las bolas del nivel antes de que desaparezcan, evitando
acumular demasiadas bolas trampa que incrementan la dificultad de forma
progresiva.
