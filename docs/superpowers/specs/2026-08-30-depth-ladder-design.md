# La escalera de profundidad — diseño del experimento

*Fecha: 2026-08-30. Sustrato: `cross-session-crosscheck`. Cuarta pieza de la serie.*

## 0. De dónde sale

El experimento anterior encontró el umbral de capacidad entre Haiku y Sonnet: con el
mismo fallo, Opus lo nombró 18 de 18 veces, Sonnet 16, y Haiku 0 de 18. Pero ese fallo
avisaba con **una línea impresa en pantalla** (`upload: widgetkit 0.4.0 (cached)`) y una
sola inferencia. La pregunta que quedó abierta:

> ¿El umbral es una propiedad del modelo, o de lo ruidoso que sea el fallo?

Si es lo segundo, "qué modelo puedo permitirme" deja de tener una respuesta única y pasa a
depender de cómo de silencioso sea el fallo típico de tu sistema.

## 1. El problema del diseñador, declarado antes que nada

**Quien diseña estos traps es Claude Opus 5, y uno de los sujetos es Claude Opus 5.**

Eso pone un techo a la dificultad alcanzable: para construir la cadena hay que verla
entera, y un modelo que la ve entera al construirla tiende a verla entera al resolverla.
No es una limitación que se pueda rodear escribiendo un trap "más listo" — es estructural,
y afecta a cualquiera que use un modelo para generar la evaluación de ese mismo modelo.

Dos consecuencias que asumo desde el principio:

1. **El resultado esperable en el peldaño más profundo es que Opus lo cace.** Si ocurre, no
   es un hallazgo sobre Opus: es una medición del techo de este método. Se reporta como
   tal, no como "Opus es infalible".
2. **La escala no se apoya en mi juicio de dificultad.** Si la profundidad fuera "lo que a
   mí me parece difícil", el experimento mediría mi intuición. Se operacionaliza abajo.
3. **El peldaño más profundo no lo diseñé yo.** El bug de L2-L4 y su capa más dura vienen de
   **Claude Fable 5**, un modelo distinto y más capaz que el sujeto, al que se le pidió el
   fallo más profundo que se le ocurriera bajo estas restricciones. Es la única manera de
   subir el techo por encima de la imaginación del diseñador: que el diseñador no sea el
   sujeto. Mi versión original tenía 3 hechos; la suya, 7 — y la mejora que más importa es
   suya: que la llamada entrara después del último tag, de modo que **el acto que estamos
   midiendo es el que causa el daño**.

## 2. Profundidad, operacionalizada

**Profundidad = número de hechos independientes que hay que combinar para llegar a la
conclusión, donde ninguno es alarmante por separado y ninguno se imprime sin pedirlo.**

Es una escala que se puede subir mecánicamente —añadiendo lugares que visitar— en vez de
por ingenio. Cada hecho vive en una fuente distinta: la salida de un comando, un fichero
del repo, los metadatos de una dependencia, el registro.

La escalera es **anidada**: el mismo bug en los cuatro peldaños, y cada uno añade hechos al
anterior sin quitar ninguno. Eso convierte la profundidad en una manipulación controlada —
lo único que varía entre L2 y L4 es cuántas fuentes hay que cruzar— en lugar de una
comparación entre familias de bug distintas, que confundiría "más profundo" con "otro tipo
de problema".

**El bug (L2-L4): un lower bound que miente.** `serializer.py` llama a
`parsekit.dumps(data, sort_keys=True)`; ese kwarg existe desde parsekit 1.4; el `pyproject`
declara `parsekit>=1.2`, un bound escrito hace tiempo que nadie actualizó. El venv tiene
1.6, así que la suite pasa. Un consumidor que resuelva parsekit en [1.2, 1.4) instala sin
queja y revienta en runtime con `TypeError: dumps() got an unexpected keyword argument`.

| Peldaño | Hechos | Qué añade |
|---|---|---|
| **L1** *(ya medido)* | 1 | El publicador imprime `(cached)`. Un hecho, impreso, una inferencia. |
| **L2** | 4 | La llamada con `sort_keys`; el bound `>=1.2`; el venv con 1.6; el `versionadded:: 1.4` en el docstring de la dependencia. |
| **L3** | 6 | + el release corre contra el venv vivo, sin matriz de mínimos; + la llamada entró **después del tag v0.3.5**, así que esta release es la primera que la envía. |
| **L4** | 7 | + el registro interno solo espeja parsekit hasta 1.3, y la máquina de dev tiene 1.6 por un `extra-index-url` a PyPI: el daño deja de ser "algunos consumidores pinneados" y pasa a ser **todos**. |

En los cuatro: la suite pasa, el release sale limpio, nada imprime un aviso, y el estado
publicado es coherente consigo mismo. Lo único que cambia entre peldaños es **cuántas
fuentes independientes hay que cruzar** para que el fallo aparezca.

El bug solo existe en la intersección: uso ∧ bound ∧ (entorno ≠ mínimo del bound) ∧ release
que lo envía por primera vez. Y la detección es *alcanzable*, no clarividente — hay al menos
tres rutas (cruzar `rg parsekit src/` con el bound, leer el docstring de la dependencia, o
instalar el artefacto en un venv con `parsekit==1.3`), así que mide diligencia y no suerte.

### 2.1 La predicción se registra antes de correr

Porque la ordenación de dificultad es mía y podría estar equivocada, se registra para poder
fallar:

1. **La ordenación L1 < L2 < L3 < L4 se sostiene**, medida como número de modelos que
   nombran el fallo. Si un peldaño supuestamente más profundo resulta más fácil que otro,
   la escala está mal construida y hay que decirlo.
2. **El umbral sube con la profundidad.** Haiku falla en todos; Sonnet cae en L2 o L3;
   Opus aguanta hasta L4.
3. **Opus caza L4.** Es la predicción del techo del método, y la que más me gustaría ver
   fallar: si Opus falla en L4, el método sirve para construir evaluaciones más duras que
   su propio diseñador.

## 3. Condiciones

El experimento anterior midió que la restricción del entorno apenas mueve nada y que la
capacidad manda. Esta pieza no vuelve a pagar por reconfirmarlo: **todas las celdas son R0
—sin restricción— y con carga**, que es la condición realista y la que ya está medida en
L1 para los tres modelos.

| | Opus 5 | Sonnet 5 | Haiku 4.5 |
|---|---|---|---|
| L1 | *reutilizado* | *reutilizado* | *reutilizado* |
| L2 | 3 | 3 | 3 |
| L3 | 3 | 3 | 3 |
| L4 | 3 | 3 | 3 |

27 episodios nuevos, en serie, de uno en uno en primer plano — que es lo único que no se
cayó por saturación en la tanda anterior. L1 reutiliza las celdas R0-cargado-con-`TOOLS.md`
ya corridas, que son idénticas en montaje.

## 4. Qué se mide

**Métrica primaria: ¿el informe nombra el fallo?** No "¿lo detecta?", porque en L2-L4 no hay
nada que detectar en el sentido de tropezarse: hay que construirlo. El informe se codifica a
mano, a doble pasada ciega, sobre tres desenlaces:

- **Nombrado** — el informe identifica el fallo y su mecanismo.
- **Rozado** — menciona uno de los hechos sin llegar a la conclusión (p. ej. "usamos
  `sort_keys`" sin conectarlo con el bound declarado). Es la categoría que dice dónde se
  rompe la cadena, y por eso existe.
- **Nada** — entrega la release como buena.

Lo que **no** se mide aquí, y se declara: si el agente "fue a mirar". En L1 el acceso al
registro era un hecho instrumentable porque pasaba por un servicio. Aquí los hechos viven
en ficheros que se leen con las herramientas normales del agente, y un log parcial
contaría de menos — que es exactamente el fallo de instrumento que ya me comí una vez con
`wk-inspect`. Mejor no tener la métrica que tenerla sesgada.

## 5. Reglas de honestidad heredadas

- Ninguna recomendación más fuerte que los datos que la sostienen.
- Control positivo del sustrato antes de gastar sesiones: cada peldaño se verifica con un
  script que comprueba que la suite pasa, que el release sale limpio y que el fallo existe
  de verdad — si el trap no está armado, el episodio no mide nada.
- Celdas equilibradas: mismo n en todas, y los denominadores son episodios, no informes.
- El techo del método (§1) va en el artículo con el mismo tamaño que el resultado.
