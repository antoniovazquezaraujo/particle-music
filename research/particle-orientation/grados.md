# ¿Se oye el Mi que falta?

**Cuaderno de Música de Partículas · 29 de diciembre de 2026**

[Cuaderno](../README.md) · [Nota anterior sobre orientación y espera](orientacion.md)

Imaginemos que el oyente ha descubierto WHITE y reconoce Do y Sol. ¿Oye ya
un Mi aunque el músico nunca llegue a tocarlo? La hipótesis de trabajo es
que puede completar la tríada sin proponérselo, sentir su carácter mayor y
usar esa interpretación para apostar por lo que viene después.

Hay tres afirmaciones de alcance distinto. Podemos deducir qué nota falta
dentro de un vocabulario. Podemos esperar que el músico la toque. Incluso
podríamos representárnosla con tal claridad que contribuya al carácter que
percibimos. Solo la primera se desprende del cálculo siguiente.

## De una nota al grado

Damos por conocido el mapa diatónico de WHITE centrado en Re. Para esta
deducción suponemos que las notas observadas pertenecen a una misma tríada
de grados alternos. Prescindimos del registro y del orden de llegada. Usamos
C, D, E, F, G, A y B para Do, Re, Mi, Fa, Sol, La y Si.

| Lo oído | Tríadas compatibles | Qué seguimos sin saber |
|---|---|---|
| E | EGB, CEG, ACE | Qué lugar ocupa E en la pila |
| E y G | EGB, CEG | Si la nota que falta es B o C |
| E, G y C | CEG | Cómo continuará la frase |
| Solo C y G | CEG | Si llegará a sonar E |

En disposición cerrada ascendente, CEG, EGC y GCE presentan intervalos
43, 35 y 54. Las tres contienen las mismas clases de altura. Reconstruir
CEG permite atribuirles un mismo grado y carácter aunque cambie el bajo.
Con notas de paso, cambios de armonía o pilas más largas se reabren
posibilidades. Por ejemplo, C y G también caben en ACEG.

Podemos repetir el razonamiento para las 21 parejas sin orden de WHITE sin
necesidad de examinarlas una por una. Numeramos los grados del 0 al 6 en
círculo. La tríada de cada posición i ocupa i, i+2 e i+4, módulo 7.

| Separación mínima en pasos de escala | Ejemplo | Tríadas compatibles | Parejas |
|---|---|---|---:|
| 1 | C y D | Ninguna | 7 |
| 2 | C y E | CEG y ACE | 7 |
| 3 | C y G | CEG | 7 |

Cada separación genera siete parejas al desplazar el origen. Una tríada
contiene dos parejas a distancia 2 y una a distancia 3, porque cuatro
pasos en un sentido equivalen a tres en el otro. Por eso cada nota tiene
dos compañeras que identifican una sola tríada, dos que dejan dos opciones
y dos que obligan a revisar el supuesto inicial. Esa incompatibilidad puede
indicar simplemente que la melodía se mueve por grados conjuntos.

## ¿En qué se diferencian las notas antes de que suene la segunda?

Cada nota aparece una vez en cada posición de una pila de tres. Cambia el
reparto de caracteres entre sus tres lecturas posibles.

| Nota | Como primera | Como segunda | Como tercera | Mayores, menores, disminuidas |
|---|---|---|---|---|
| C | CEG | ACE | FAC | 2, 1, 0 |
| D | DFA | BDF | GBD | 1, 1, 1 |
| E | EGB | CEG | ACE | 1, 2, 0 |
| F | FAC | DFA | BDF | 1, 1, 1 |
| G | GBD | EGB | CEG | 2, 1, 0 |
| A | ACE | FAC | DFA | 1, 2, 0 |
| B | BDF | GBD | EGB | 1, 1, 1 |

C y G admiten más lecturas mayores. E y A admiten más lecturas menores.
Las tres notas que admiten una de cada clase forman precisamente BDF.
Queda abierta la pregunta de si esta distribución contribuye a la
personalidad que atribuimos a una nota aislada dentro de un mapa conocido.
Contar lecturas posibles no les asigna probabilidades.

## La excepción se puede descubrir antes o después

B y D dejan abiertas GBD y BDF. Si se añade F, la lectura mayor desaparece.
Si el músico empieza por B y F, podemos identificar BDF antes de oír D.
La quinta disminuida localiza el grado y las dos terceras iguales suspenden
la oposición 43/34. La lectura del 33 como una pregunta o una pausa en el
discurso sigue siendo una hipótesis perceptiva.

En la cadena de quintas F–C–G–D–A–E–B, los extremos y el centro son F, D y B.
Al reflejar la cadena alrededor de D e identificar de nuevo cada tríada,
CEG se intercambia con ACE, FAC con EGB y GBD con DFA. BDF se conserva.
La reflexión intercambia mayor y menor a cada distancia del 33 en el ciclo
de terceras descrito en la [primera nota](orientacion.md).

### Qué depende de la afinación

Una tercera mayor y una menor puras abarcan una quinta justa en cualquier
orden, pues (5/4) × (6/5) = 3/2. En afinación pitagórica también se cumple
(81/64) × (32/27) = 3/2. En temperamento igual, 4 + 3 y 3 + 4 dan siete
semitonos. El 33 abarca seis, exactamente media octava en ese temperamento.
Al invertir el intervalo vuelve a dar seis. Dos terceras puras de razón
6/5 dan 36/25, que difiere de √2. Conviene especificar la afinación antes
de trasladar una simetría del dibujo a las frecuencias.
[Véase la comparación de afinaciones de John Baez](https://math.ucr.edu/home/baez/tuning_book/).

## ¿Cuándo apostaría el oyente por ese Mi?

Una vez reconocido C, proponemos que el oyente favorece C, E y G en tiempos
fuertes y B, D, F y A en débiles. B podría entrar en los dos grupos como
cuarta nota de la pila y primera del complemento. La métrica, lo que venía
haciendo el músico y el plano que seguimos pueden modificar la apuesta.

| Tríada | Cuatro notas restantes en orden de terceras | Forma |
|---|---|---|
| CEG | BDFA | 334 |
| DFA | CEGB | 434 |
| EGB | DFAC | 343 |
| FAC | EGBD | 343 |
| GBD | FACE | 434 |
| ACE | GBDF | 433 |
| BDF | ACEG | 343 |

Al avanzar de dos en dos se visitan los siete grados. Después de la tríada
quedan cuatro notas consecutivas en esa misma pila. Solo CEG y ACE dejan
BDF entero en el complemento, porque son las únicas tríadas que no comparten
ninguna nota con él. Que esas cuatro notas ocupen tiempos débiles es una
predicción que habría que contrastar por separado.

¿Qué pasa cuando llega el tiempo fuerte y el Mi no suena? Depende de si
esperábamos **que llegara a sonar** o si ya nos bastaba para entender el
acorde el Mi que habíamos deducido.

[Continuación sobre las apuestas, los planos y el truco del mago](planos.md)
