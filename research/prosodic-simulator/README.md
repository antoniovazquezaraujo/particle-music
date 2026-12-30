# Prosodic Simulator

Di «Mañana viene María» como pregunta y como afirmación. ¿Qué cambia en
la última vocal? Este experimento permite escuchar una misma frase con
distintos finales sin tener que repetirla delante del micrófono.

## Abrir el simulador

Desde la raíz del repositorio, con Python 3 y un navegador. Probado con
Python 3.14 en Linux. La primera instalación requiere acceso a internet.

```sh
python3 -m venv .venv-prosody
.venv-prosody/bin/python -m pip install praat-parselmouth==0.4.7
.venv-prosody/bin/python research/prosodic-simulator/simulator.py
```

Abre [el simulador local](http://127.0.0.1:4402/) y usa Ctrl+C para terminar.
La síntesis se ejecuta en el equipo. Las cuatro últimas combinaciones de
texto e idioma se conservan en memoria para reutilizar la misma grabación.

## Escribir en los renglones

Cada renglón sube un semitono respecto al de abajo. Cada columna contiene
una sílaba o un fragmento, en orden de lectura. El ancho de la columna es
fijo. La duración real depende de la pronunciación.

1. Pulsa **Nueva frase**. En la primera columna, pulsa el renglón de Do 4
   y escribe `Ma-`. Pulsa Enter, sube dos renglones con ↑ y escribe `ña-`.
   Pulsa Enter, baja dos renglones y escribe `na`. Al escuchar oirás «Mañana».
2. Un guion al final une la celda con la siguiente. Sin guion se separan
   las palabras. Enter o la barra espaciadora avanzan a la siguiente celda.
   Pulsa otro renglón en la misma columna para mover la sílaba.
3. **+ Sílaba** añade una columna al final. **Insertar después** o Mayús+Enter
   abren sitio después de la sílaba seleccionada. Puedes quitarla con
   **Quitar sílaba**. Las celdas vacías no se pronuncian.
4. En la columna **Fin**, pulsa el renglón de destino del último glissando.
   **Quitar final** mantiene la altura de la última sílaba hasta el cierre.

El texto con marcas se actualiza al escribir. En sentido inverso, cada marca
abre una columna. Se conserva el comienzo sin marcas en el cuadro de texto.
Tú eliges dónde separar las sílabas. Al escuchar se ilumina la celda activa. La voz lee la frase entera y enlaza
las alturas. Reduce **Glissando** para sostener cada tono durante más tiempo.

## Elegir la última nota

```text
(c4)Mañana vi(e4)ene Ma(g4)ría(c4)
(c4)Mañana vi(e4)ene Ma(g4)ría(b4)
```

En ambos casos la voz llega a Sol 4 al comenzar «ría». En la primera frase
baja a Do 4 y en la segunda sube a Si 4. Con dos o más marcas interiores,
el arco hacia **Fin** dura los mismos milisegundos que el arco anterior,
con el mismo ajuste de curvatura. Por ejemplo, si las dos últimas sílabas
empiezan con 209 ms de diferencia y **Glissando** vale el 35 %, los dos
últimos arcos duran unos 73 ms cada uno.

Se reserva aparte un tiempo de llegada para sostener **Fin**. Es la mitad
del tramo sonoro original desde la última marca, hasta 90 ms. Si el arco y
el cierre no caben, se prolonga la voz al final sin mover el comienzo de
las sílabas. La versión A conserva su duración original. La gráfica muestra
los tiempos de la versión B. Sin **Fin** la voz mantiene la última altura.
Si falta un arco anterior, se usa el porcentaje del tramo disponible antes
del cierre.

También puedes escribir solo el destino, por ejemplo `¿Vienes? (e4)` o
`¿Vienes(e4)?`. En ese caso el glissando parte de la altura natural de la
voz al inicio del **Tramo final**. Se admite una sola marca de destino.

## Marcar notas a lo largo de la frase

```text
(c4)Mañana vi(e4)ene Ma(g5)ría
```

La voz pronuncia «Mañana viene María» de una vez. Arranca en Do 4, llega
a Mi 4 en la primera «e» de «viene» y a Sol 5 al comenzar «ría». La última
nota se mantiene hasta el final sonoro. Sol 5 son unos 784 Hz, muy arriba
para esta voz. Prueba (g4) para una comparación más cercana al habla.

- Escribe cada nota justo antes de su texto. Acepta mayúsculas, minúsculas,
  sostenidos y bemoles, por ejemplo (C4), (f#4) y (Bb3), entre C2 y C6.
- Puedes dejar texto sin marcar al comienzo para conservar su entonación
  original. Una sola marca interior fija la altura de ahí en adelante. Se admiten
  hasta 160 caracteres de frase, sin contar las marcas.
- **Glissando** controla cuánto dura el movimiento entre cada pareja de
  marcas. Al 80 % se sostiene la primera nota durante el primer 20 % del
  intervalo y se llega a la siguiente justo en su marca. Al 100 % el
  movimiento comienza de inmediato. **Arco** modifica cada transición.
- Los puntos de la gráfica muestran las notas y debajo aparecen sus tiempos
  desde el inicio. Praat indica los límites de palabras y fonemas. Dentro
  de cada palabra se estima el punto por la proporción entre letras y
  fonemas. Las letras mudas, los dígrafos y las contracciones pueden
  desplazarlo. Una consonante sorda no adquiere altura aunque lleve marca.

**Quitar marcas** devuelve los controles de dos notas para el final de la
frase. **Cargar ejemplo** recupera el ejemplo de arriba.

## Dos comparaciones sin marcas

Pulsa **Quitar marcas**. Conserva el texto, la puntuación y la pronunciación. Usa un tramo de
380 ms y un arco de cero semitonos. Pulsa **Escuchar** en cada ensayo.

1. Deja el destino en Sol 3. Compara una subida desde Do 3 con una bajada
   desde Si 3. Llegan a 196 Hz desde lados distintos y recorren distancias
   distintas. Para igualar también la distancia, prueba Fa 3 y La 3.
2. Deja la partida en Do 3. Prueba Sol♭ 3, Sol 3 y Si 3. Al cambiar el
   destino también cambia el intervalo. ¿Qué variante invita a contestar?

**Comparar A / B** reproduce primero la voz original y luego la modificada.
**WAV de B** guarda esta última. El arco añade una desviación en el centro
del glissando. Un arco positivo puede producir una subida y una bajada
aunque se elija la misma nota para la partida y el final.

## Qué se controla

[Praat](https://praat.org/manual/Create_SpeechSynthesizer___.html) genera
una voz sintética con eSpeak NG. La selección de idioma cambia la lectura
del texto. El usuario elige la curva que quiere explorar. Una voz de
referencia por idioma no reproduce la diversidad prosódica de sus dialectos.

Sin marcas, Praat identifica el último instante con altura estimable. Desde ahí se
cuenta hacia atrás el tramo pedido, limitado por la voz disponible. La
curva se enlaza con la entonación previa mediante una transición de unos
65 ms cuando hay margen. Recorre el intervalo en semitonos con entrada y
salida suaves durante el 80 % del tramo y mantiene el destino el 20 %
restante. La referencia es La 4 a 440 Hz. La resíntesis por solapamiento
respeta los segmentos sordos. El modo sin marcas conserva la duración.

La gráfica dibuja el objetivo, no una medición. Conviene empezar con
frases terminadas en vocal. Si hay pausas, pocas muestras sonoras o saltos
grandes, parte de la curva puede no oírse o sonar artificial. La prueba
permite comparar contornos. No establece una tónica en el habla ni demuestra
que terminar cerca de un tritono convierta una frase en pregunta.

## Comprobar el resultado

Con Node 22 para las pruebas de edición y el entorno de Python para la síntesis.

```sh
node --test research/prosodic-simulator/staff.test.mjs
.venv-prosody/bin/python -m unittest discover -s research/prosodic-simulator -v
```

La prueba del tramo final estima la frecuencia de la señal resultante durante
una ventana de 50 ms cerca del final sonoro y admite una desviación del
2 % en los ejemplos de referencia. También se verifican las tres alturas
del ejemplo marcado con un margen del 2,5 % y el destino del glissando
final con un margen del 3,5 %. Los demás controles comprueban la
duración, la reutilización del original, el arco, las voces y la entrada.
