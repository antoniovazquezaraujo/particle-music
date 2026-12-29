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

## Dos comparaciones

Conserva el texto, la puntuación y la pronunciación. Usa un tramo de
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

Praat identifica el último instante con altura estimable. Desde ahí se
cuenta hacia atrás el tramo pedido, limitado por la voz disponible. La
curva se enlaza con la entonación previa mediante una transición de unos
65 ms cuando hay margen. Recorre el intervalo en semitonos con entrada y
salida suaves durante el 80 % del tramo y mantiene el destino el 20 %
restante. La referencia es La 4 a 440 Hz. La resíntesis por solapamiento
conserva la duración de la señal y respeta los segmentos sordos.

La gráfica dibuja el objetivo, no una medición. Conviene empezar con
frases terminadas en vocal. Si hay pausas, pocas muestras sonoras o saltos
grandes, parte de la curva puede no oírse o sonar artificial. La prueba
permite comparar contornos. No establece una tónica en el habla ni demuestra
que terminar cerca de un tritono convierta una frase en pregunta.

## Comprobar el resultado

```sh
.venv-prosody/bin/python -m unittest discover -s research/prosodic-simulator -v
```

La prueba de altura estima la frecuencia de la señal resultante durante
una ventana de 50 ms cerca del final sonoro y admite una desviación del
2 % en los ejemplos de referencia. Los demás controles comprueban la
duración, la reutilización del original, el arco, las voces y la entrada.
