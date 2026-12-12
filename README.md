# JUEGO DEL AHORCADO EN PYTHON

Este proyecto consiste en un juego del ahorcado desarrollado en Python, donde el jugador debe adivinar una palabra oculta ingresando letras.

El programa selecciona una palabra aleatoria y el jugador tiene un máximo de 6 errores para descubrirla.

## Autor

**Jostin Villavicencio**

Proyecto final desarrollado en Python con el objetivo de practicar todos los módulos previamente vistos que incluyen: condicionales, bucles, estructura de datos y funciones.

## Problema identificado

El problema consiste en desarrollar un juego interactivo que permita al usuario adivinar una palabra oculta mediante el ingreso de letras.

Para lograrlo, es necesario que el programa pueda seleccionar una palabra aleatoriamente, verificar si las letras ingresadas son correctas o incorrectas, mostrar el progreso del jugador y controlar la cantidad de errores permitidos.

Además, se busca aplicar los conocimientos básicos de programación en Python, como funciones, listas, ciclos y estructuras condicionales.

## ¿Cómo se abordó la solución?

Para solucionar el problema, se desarrolló un programa en Python utilizando diferentes herramientas y estructuras de programación.

La solución se implementó mediante los siguientes pasos:

1. **Selección de palabras:** Se creó una lista de palabras y se utilizó la librería `random` para seleccionar una de manera aleatoria.

2. **Creación de una función:** Se implementó la función `obtener_palabra()` para organizar el código y seleccionar la palabra secreta.

3. **Ocultar la palabra:** Se utilizó una lista de guiones bajos `_` para representar las letras que el jugador debe descubrir.

4. **Ingreso de letras:** Mediante `input()`, el usuario puede introducir una letra en cada turno.

5. **Verificación de letras:** Se utilizaron las condiciones `if` y `else` para comprobar si la letra ingresada pertenece a la palabra.

6. **Actualización de la palabra:** Mediante un ciclo `for`, se recorren las posiciones de la palabra para mostrar las letras acertadas.

7. **Control de errores:** Se implementó un contador que aumenta cuando el jugador introduce una letra incorrecta.

8. **Finalización del juego:** Se utilizó un ciclo `while` que mantiene el juego activo hasta que el jugador descubre la palabra o alcanza los 6 errores.

De esta manera, se consiguió desarrollar un juego funcional que permite practicar los fundamentos de programación de una forma interactiva.


##  Objetivo del programa

Adivinar la palabra secreta antes de cometer 6 errores.


##  Características del programa

- Selección aleatoria de palabras.
- Uso de funciones con `def`.
- Implementación de listas.
- Uso de ciclos `while` y `for`.
- Condicionales `if` y `else`.
- Identificación de letras correctas e incorrectas.
- Límite de 6 errores.
- Mensajes de victoria y derrota.

## Tecnologías utilizadas

- Python 3
- Librería `random`
- Visual Studio Code

##  Estructura del proyecto

```text
Juego-del-Ahorcado/
│
├── ahorcado.py
└── README.md
```

## Instalación y ejecución

### 1. Descargar el proyecto

Descarga los archivos del repositorio de GitHub.

### 2. Abrir el proyecto

Abre la carpeta del proyecto en Visual Studio Code o en cualquier editor compatible con Python.

### 3. Ejecutar el programa

Escribe el siguiente comando en la terminal:

```bash
JuegoDelAhorcado.py
```

## ¿Cómo jugar?

1. El programa selecciona una palabra aleatoria.
2. La palabra aparece oculta mediante guiones bajos `_`.
3. El jugador debe introducir una letra.
4. Si la letra es correcta, aparece en la palabra.
5. Si la letra es incorrecta, se suma un error.
6. El jugador tiene un máximo de 6 errores.
7. Si descubre la palabra completa, gana.
8. Si alcanza los 6 errores, pierde.

## Ejemplo de ejecución

```text
=================================
       JUEGO DEL AHORCADO
=================================

_ _ _ _ _

Introduce una letra: q

q _ _ _ _

Introduce una letra: u

q u _ _ _

Introduce una letra: i

q u i _ _

Introduce una letra: t

q u i t _

Introduce una letra: o

¡Ganaste!
La palabra era: quito
```
##  Conceptos de programación utilizados

| Concepto | Descripción |
|----------|-------------|
| `import random` | Importa la librería para seleccionar palabras aleatorias. |
| `def` | Permite crear funciones. |
| `random.choice()` | Selecciona una palabra aleatoria de una lista. |
| `while` | Mantiene el juego activo mientras se cumplan las condiciones. |
| `for` | Recorre las letras de la palabra. |
| `if` | Comprueba si una condición es verdadera. |
| `else` | Ejecuta instrucciones cuando una condición es falsa. |
| `input()` | Permite ingresar letras desde el teclado. |
| `print()` | Muestra mensajes en pantalla. |
| `list` | Permite almacenar palabras y letras. |

## Reglas del juego

- El jugador debe ingresar letras para descubrir la palabra.
- Las palabras se seleccionan aleatoriamente.
- Cada letra incorrecta aumenta el contador de errores.
- El máximo permitido es de 6 errores.
- El jugador gana cuando descubre todas las letras.
- El jugador pierde cuando alcanza los 6 errores.

## Palabras disponibles

El juego contiene las siguientes palabras:

- sol
- quito
- programacion
- computadora
- raptor

## 12/12/2026


