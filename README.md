🌐 **Español** | [English](README.en.md)

## Música de Partículas: Un nuevo marco para la comprensión de la armonía musical

Este documento presenta un nuevo marco para entender la armonía musical, basado en la estructura matemática y las leyes de la percepción humana. Se propone una reinterpretación de la música, alejándose de las convenciones tradicionales y ofreciendo un enfoque más intuitivo y preciso.

**Ideas Clave:**

* **Representación de Escalas:** Se redefine la notación de las escalas musicales, utilizando su nota central y un sistema numérico para representar sus grados. Se distinguen siete escalas base (WHITE, BLUE, RED, GREEN, PINK, TONES y BLACK), además de vistas compactas de dos letras (`WHITE UU`, `WHITE DD`, `WHITE DU`, `WHITE UD`, etc.) y de tres letras en GREEN y PINK (`GREEN UDD`, `PINK UUD`, etc.).
* **El Tritono como Elemento de Tensión:** Se explora el papel del tritono como un elemento central de tensión e incertidumbre en la música. 
* **Las Tríadas como Bloques Básicos:** Se propone un nuevo sistema para nombrar y comprender las tríadas, usando números para representar sus intervalos. Se analizan las emociones que evocan las diferentes tríadas.
* **Modulación como Cambio de Centro Tritonal:** Se explica cómo la modulación se basa en la adición de nuevos centros tritonales, sin cambiar el centro tonal original. Los tritonos se leen orientados por su orden en la escala y la inversión (KEY + 6) se trata como una operación separada.
* **Acordes como Pilas de Partículas:** Se introduce un sistema de notación para acordes, usando la escala, el modo y la densidad del acorde. 
* **"Partículas" Musicales:** Se analizan las pilas de notas (partículas) que se forman al apilar notas de una escala. Cada pila tiene un significado particular que refleja la sensación de claridad, oscuridad o desorientación.

**Principales Hallazgos:**

* La música no es un invento del ser humano, sino un descubrimiento de la armonía matemática.
* El tritono juega un rol fundamental en la generación de tensión y la percepción del oyente.
* Cada combinación de notas (partícula) tiene un significado específico que se relaciona con la percepción del oyente.
* El nuevo marco ofrece una forma más intuitiva y precisa de analizar y comprender la armonía musical.

**Este documento es un trabajo en progreso y ofrece una nueva perspectiva sobre la armonía musical. Se espera que este trabajo sirva como punto de partida para futuras investigaciones y desarrollos en este campo.** 

Se pueden descargar los ficheros `particle-music.pdf` (español) y `particle-music-en.pdf` (inglés) de la última versión en https://github.com/antoniovazquezaraujo/particle-music/releases/latest

## Marcos ASCII de 12 cuadros

En WHITE DU desaparecen F y B. Los dos últimos marcos muestran la misma vista con notas y con marcas de ocupación.

```text
WHITE     WHITE DU  WHITE DU
|G|.|A|   |G|.|A|   |x|.|x|
|.| |.|   |.| |.|   |.| |.|
|F| |B|   |.| |.|   |.| |.|
|E| |C|   |E| |C|   |x| |x|
|.|D|.|   |.|D|.|   |.|x|.|
```

Empieza en la casilla inferior central y avanza en sentido horario hacia la izquierda. Cada paso es un semitono.
El punto indica una casilla vacía. Los tres espacios interiores quedan fuera del recorrido.
Usa letras para las notas (minúsculas para bemoles), números para los grados o `x` para la geometría.

Usa ASCII para comparaciones y ejemplos breves. Conserva los marcos TikZ del libro para presentar cada escala,
para las figuras principales y cuando las líneas rojas indiquen los tritonos.
