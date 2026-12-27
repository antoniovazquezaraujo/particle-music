# Música de Partículas · ¿Cómo se orienta el oyente?

**Cuaderno de teoría, 27 de diciembre de 2026.** Material para revisar con el
[manuscrito de Música de Partículas](../../latex/particle-music.tex).
La prioridad es explicar los fundamentos antes de diseñar aplicaciones de
modulación. Esta nota recoge una hipótesis de escucha y las deducciones
matemáticas que permiten precisar sus límites.

## El árbol, la puerta y la historia

Cae un árbol. Al oír el estruendo buscamos la causa en algo que ya ocurrió.
Alguien llama a la puerta. El ritmo y la fuerza de los golpes pueden hacernos
imaginar quién llama y con qué ánimo. ¿Será el vecino que vuelve a quejarse
de la gotera? Ya estamos atribuyendo una intención a quien produce el sonido.

Al disponernos a escuchar música podemos adoptar una tercera actitud.
Suponemos que alguien ha elegido qué hacernos oír y en qué orden. Intentamos
averiguar qué historia nos está contando. Una pausa puede hacernos esperar
una respuesta incluso cuando conocemos la obra y sabemos cómo continúa.

La hipótesis se refiere a esa actitud. No exige que toda escucha sea así ni
que acertemos al atribuirle una intención al músico. Conviene distinguir
**qué espero oír** de **si creo que ha terminado de hablar**. Una respuesta
previsible puede seguir pendiente.

Los estudios de [Pearce sobre aprendizaje y predicción musical](https://doi.org/10.1111/nyas.13654)
y de [Cheung y colaboradores sobre expectativas sensoriales y cognitivas](https://www.marcus-pearce.com/assets/papers/CheungEtAl2023.pdf)
dan contexto a la primera pregunta. La lectura narrativa de las partículas
que sigue es una propuesta nuestra.

## El mapa que reconstruimos

Imaginemos que oímos Si–Re–Fa y reconocemos la escala diatónica de teclas
blancas, WHITE centrada en Re. Podemos saber exactamente dónde estamos
y seguir preguntándonos qué viene después. Conviene separar cuatro preguntas.

| Pregunta | Información que buscamos |
|---|---|
| ¿En qué mapa estoy? | Qué escalas son compatibles con lo oído. |
| ¿Dónde estoy en él? | Qué grado puede originar la pila. |
| ¿Qué carácter tiene? | Cómo se ordenan sus intervalos. |
| ¿Para qué me han traído aquí? | Qué papel le atribuimos en el discurso. |

Trabajamos con doce clases de altura por octava y distancias en semitonos
iguales. La serie armónica motiva el interés por relaciones sencillas entre
frecuencias. La elección del temperamento igual es un supuesto adicional
([explicación acústica de la UNSW](https://newt.phys.unsw.edu.au/jw/musFAQ.html)).
También adoptamos como regla tomar un grado, saltar el siguiente y repetir.
Queda por explicar por qué esa forma de apilar resulta útil para el oyente.

Tres notas ordenadas permiten comparar dos intervalos consecutivos. Do–Mi–Sol
da 4 y 3 semitonos, o **43**. La–Do–Mi da **34**. Si reflejamos el orden
interválico, una forma se convierte en la otra. Si–Re–Fa da **33** y conserva
su forma al reflejarla. Es una tríada disminuida. La semidisminuida añade otra
nota y da **334**. El orden de los intervalos describe una asimetría. Asignarle
un significado emocional requiere otro argumento.

## El gris entre blanco y negro

En WHITE hay tres tríadas 43 y tres 34. Todas abarcan siete semitonos. La
séptima, 33, abarca seis y contiene el único tritono, Fa–Si. Dentro de WHITE
su forma basta para identificar el grado. Contar una aparición entre siete
grados no nos dice con qué frecuencia va a tocarla el músico.

Imaginemos que el músico cuenta una historia alternando blanco y negro.
Aparece un gris. ¿Es una pregunta, un aviso, una pausa entre mensajes?
La idea de **provisionalidad** propone que el oyente espera que se reanude
el contraste. El gris puede ser muy expresivo precisamente por dejar algo
pendiente. Su simetría por sí sola no obliga al músico a marcharse.

Si el músico insiste, el oyente puede acabar pensando «vamos a acampar aquí».
Lo que parecía puntuación puede convertirse en el asunto de la historia.
Cabe que la repetición cambie la expectativa aun cuando la geometría se conserve.

El [blues de tres acordes de séptima](https://www.teoria.com/en/articles/2026/harmo/blues.php)
ayuda a precisar esta idea. En Do–Mi–Sol–Si♭, la pila 433 reúne un 43 inferior
y un 33 superior. I7, IV7 y V7 pueden compartir esa forma y cumplir funciones
distintas. Aceptar un tritono en un lugar de reposo y aceptar una tríada 33
aislada como reposo son dos cuestiones distintas. El blues deja abierta la
pregunta sobre el efecto de la repetición.

### ¿Y si se invierte el tritono?

De Si a Fa hay seis semitonos y de Fa a Si, otros seis. Podemos dividir
cada recorrido en dos partes iguales y obtener Si–Re–Fa y Fa–La♭–Si.
Al desplazar WHITE seis semitonos, Fa y Si intercambian sus lugares y las
otras cinco notas cambian. Oír solo la pareja deja abiertas ambas lecturas.
La nota intermedia distingue las dos pilas. Esto aclara qué información
aporta el 33 completo frente al tritono aislado. Queda por averiguar si
el oyente contempla ese cambio de mapa o si basta la expectativa de que
vuelva a aparecer un 43 o un 34 dentro del mapa que ya conoce.

## ¿Puede orientarnos un tritono que aún no ha sonado?

Si aceptamos provisionalmente que el 33 actúa como punto de repulsión, podemos
preguntarnos qué significa acercarse. En WHITE, avancemos de una tríada a la
que empieza en su segunda nota. Las vecinas comparten dos notas. Al cerrar el
ciclo obtenemos este recorrido, que también podemos leer en sentido contrario.

```text
Si–Re–Fa → Re–Fa–La → Fa–La–Do → La–Do–Mi
    ↑                                ↓
Sol–Si–Re ← Mi–Sol–Si ← Do–Mi–Sol ←──┘
```

Contemos el menor número de pasos hasta Si–Re–Fa en cualquiera de los dos
sentidos. Cada fila agota los grados que están a esa distancia.

| Pasos | Mayor 43 | Menor 34 | Notas comunes con Si–Re–Fa |
|---|---|---|---|
| 0 (Si–Re–Fa, 33) | — | — | 3 |
| 1 | Sol–Si–Re | Re–Fa–La | 2 |
| 2 | Fa–La–Do | Mi–Sol–Si | 1 |
| 3 | Do–Mi–Sol | La–Do–Mi | 0 |

**Cada distancia positiva ofrece una opción mayor y otra menor.** Do–Mi–Sol
y La–Do–Mi conservan la distancia al cambiar de carácter. Do–Mi–Sol y
Fa–La–Do conservan el carácter al cambiar de distancia. Este equilibrio es
exacto para la métrica elegida. Para anticipar cuándo aparecerá el 33 hace
falta además algún supuesto sobre cómo se desplaza el músico. Puede saltar
directamente a cualquier grado.

### Otra pregunta da otra distancia

¿Cuántas notas podemos apilar hacia arriba antes de completar el primer
tritono? La barra precede a la nota que lo completa.

```text
La–Do–Mi–Sol–Si–Re | Fa      6
Do–Mi–Sol–Si–Re    | Fa      5
Re–Fa–La–Do–Mi–Sol | Si      6
Si–Re              | Fa      2
```

Do y La empataban en el ciclo. Aquí empatan La y Re, aunque Re está a un
solo paso de Si en el ciclo. La diferencia se explica por la dirección.
Desde Re acabamos de dejar atrás Si y tardamos en volver a encontrarlo.
Conviene decidir si queremos medir vecindad o anticipar la llegada de una
nota al prolongar una pila. La elección cambia qué lugares llamaríamos seguros.

## Cuando hay más de un tritono

En doce clases de altura, cada nota tiene una sola pareja a seis semitonos.
Las doce se reparten en seis parejas disjuntas. Elegir siete notas obliga a
completar al menos una pareja. WHITE alcanza ese mínimo.

En un conjunto de **N** notas distintas con **T** tritonos, quitar un extremo
de cada pareja basta para eliminarlos todos. Como las parejas son disjuntas,
es imprescindible quitar al menos T notas. El máximo libre de tritonos es,
por tanto, **N − T**. Si imponemos además un orden de apilamiento, esta cifra
es una cota superior para cada punto de partida.

Al pasar de uno a dos tritonos en siete notas, el máximo baja de seis a cinco.
La distribución de las parejas también importa.

| Familia | Tritonos | Tríadas 33 | Otras tríadas que contienen tritono | Tríadas 44 |
|---|---:|---:|---|---:|
| WHITE | 1 | 1 | — | 0 |
| BLUE | 2 | 2 | — | 1 |
| RED | 2 | 0 | 24 y 42 | 1 |
| GREEN | 2 | 2 | — | 1 |
| PINK | 2 | 2 | — | 1 |

RED obliga a precisar **qué repele**. Si es el 33, en RED no hay ninguno.
Si es el tritono, hay dos. Si es la simetría, el 44 también la posee, aunque
sus notas no forman ningún tritono. Una tríada 44 construida según nuestra
regla descarta WHITE entre estas cinco familias. Por sí sola no identifica
la nueva familia ni demuestra que haya cambiado la escala. También cabe que
el mapa inicial fuera incorrecto o que se haya tocado una nota ajena a él.

La conjetura narrativa es que, al alejarnos de una referencia, podemos estar
acercándonos a otra. Quizá el contraste «el bien y el mal» ceda entonces al
de «el mejor y el peor» de los lugares disponibles. Queda por explicar si
esto dificulta la orientación, reduce la sensación de descanso o produce
ambos efectos. El límite N − T solo habla de conjuntos de notas.

## Preguntas para continuar

1. ¿Qué permite reconocer un mapa y adoptar una dirección antes de oír su
   tritono? ¿Qué parte del cálculo presupone que ya conocemos la escala?
2. ¿Puede el oyente saber cómo continuará una frase y seguir sintiendo que
   reclama respuesta? ¿Cuándo deja de interpretar el gris como puntuación?
3. ¿Qué predicciones distintas hacen en RED las hipótesis del 33, del
   tritono y de la simetría? ¿Qué cambia al conservar la pareja Fa–Si
   e intercambiar su orientación mediante un desplazamiento de seis semitonos?
4. Con varias parejas, ¿qué información perderíamos al resumir sus distancias
   en un único número? Antes de promediar, conviene precisar qué se intenta
   explicar.

[Estudio reproducible, tablas por grado y datos](README.md)
