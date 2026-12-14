# Memoria como modelo (MeMo): qué parte es la memoria y qué parte es el protocolo

Borrador del 6 de diciembre de 2026. Nada ejecutado: este documento es solo
diseño. Las predicciones P1–P8 quedaron aceptadas y fijadas el 7 de diciembre de
2026, antes de cualquier llamada; un cambio posterior va como enmienda fechada.

**Enmienda del 7 de diciembre de 2026 (revisión, antes de cualquier llamada).**
Las predicciones no cambian. Cambian la muestra, la puerta de calibración, dónde
corren los brazos D y F, y la sección de corpus abiertos (§«Abierto»). Cada
cambio lleva la marca «(enm. 7-dic)» en su sitio. Origen de las cifras nuevas:
el HTML v2 del paper (20 de mayo de 2026), leído el 7 de diciembre, y el catálogo
público de OpenRouter consultado ese mismo día.

Paper: *MeMo: Memory as a Model* (Quek et al., arXiv
[2605.15156](https://arxiv.org/abs/2605.15156), 14 de mayo de 2026).

## Qué hace el paper

Un modelo pequeño (la **memoria**) se entrena por fine-tuning sobre pares
pregunta-respuesta sintéticos («reflexiones») que un modelo generador destila del
corpus en cinco pasos; el quinto, la síntesis entre documentos, aporta casi todos
los pares. En inferencia, un modelo grande congelado (el **ejecutivo**) no ve
nunca el corpus: le hace subpreguntas a la memoria con un protocolo de tres
etapas (anclaje, identificación de entidad, búsqueda de respuesta) con
presupuestos de 1, 7 y 8 interacciones.

Lo compara con BM25, NV-Embed-V2, HippoRAG2 y Cartridges en BrowseComp-Plus,
NarrativeQA y MuSiQue, con Qwen2.5-32B y Gemini-3-Flash como ejecutivos.

## Lo que sale de sus propias tablas

Todo lo de esta sección está en el paper; solo cambia la lectura.

**1. A la recuperación no le dan el protocolo.** Los baselines recuperan una vez
(top-k = 9) y responden. MeMo conversa hasta 16 turnos. La ablación del apéndice
J.2 da el MeMo de una sola pasada (ejecutivo Qwen2.5-32B):

| | MeMo, una pasada | NV-Embed-V2 | HippoRAG2 | MeMo, protocolo |
|---|---|---|---|---|
| BrowseComp-Plus | 32,56 | 50,67 | 56,11 | 54,22 |
| NarrativeQA | 24,80 | 20,59 | 21,39 | 26,85 |
| MuSiQue | 37,57 | 37,47 | 42,17 | 48,30 |

A igualdad de turnos, la memoria en pesos pierde por 18–24 puntos en
BrowseComp-Plus, empata o pierde en MuSiQue y gana solo en NarrativeQA. No hay
ningún brazo de recuperación con varios turnos, así que el paper no permite
separar el sustrato (pesos frente a índice) del protocolo.

(enm. 7-dic) El 26,85 de NarrativeQA sale de la tabla 2. La fila estructurada de
la propia ablación J.2 da 26,39. La diferencia no cambia la lectura, pero el
artículo debe citar la fuente de cada cifra. En el texto leído no consta el
tamaño de memoria de estas filas. Los baselines usan k = 9 con *backoff*: bajan
k hasta que el contexto cabe en la ventana del ejecutivo. Con Gemini (1M tokens)
el *backoff* no se activa.

**2. Con Gemini, varios baselines no superan al modelo sin contexto.** Tabla 13
frente a tabla 2, ejecutivo Gemini-3-Flash:

| | Sin contexto | BM25 | NV-Embed-V2 | HippoRAG2 | MeMo |
|---|---|---|---|---|---|
| NarrativeQA | 26,62 | 14,33 | 26,62 | 23,21 | 53,58 |
| MuSiQue | 41,80 | 23,20 | 46,60 | 57,00 | 60,20 |

En NarrativeQA ningún baseline de recuperación mejora al ejecutivo a libro
cerrado, y BM25 lo empeora en los dos benchmarks. El protocolo de MeMo sí deja al
ejecutivo decidir si necesita la memoria. Parte de la ventaja puede venir de que
el ejecutivo conserva su propio conocimiento, no de la memoria entrenada.

**3. La actualización continua pierde mucho.** Fusionar dos memorias (K = 2,
corpus disjuntos) baja NarrativeQA de 26,85 a 15,81 con Qwen y de 53,58 a 34,47
con Gemini, en la mejor de 14 configuraciones. Reentrenar cuesta Θ(K²).

**4. El coste.** Generar los datos: 150–240 horas de GPU por benchmark. Entrenar
la memoria de 14B: 90–180 horas (H200). Para corpus de 3.541, 10 y 5.296
documentos, entre 0,66 y 1,64 millones de pares. LoRA, la vía barata, pierde
11–15 puntos frente al fine-tuning completo en el modelo de 1,5B (BrowseComp-Plus
29,78 frente a 44,11; MuSiQue 31,53 frente a 42,90).

## Lo que el paper no prueba

- Recuperación multi-turno con el mismo protocolo y presupuesto.
- El protocolo con una memoria vacía o sin entrenar.
- Hechos que **cambian**: la fusión asume corpus disjuntos. No hay ninguna
  actualización que contradiga algo ya aprendido, ni borrado.
- Preguntas cuya respuesta no está en el corpus: qué contesta la memoria y si el
  ejecutivo se lo cree.
- Procedencia. El propio apartado de impacto lo reconoce como riesgo.
- Coste por consulta frente a RAG y número de consultas que amortiza el
  entrenamiento.
- Corpus pequeños (decenas o cientos de documentos), que es el tamaño de casi
  cualquier memoria de agente real.

## Preguntas

1. Con el mismo protocolo y presupuesto, ¿cuánto de la ventaja de MeMo sobrevive
   si la memoria es un buscador corriente?
2. ¿Cuánto aporta el protocolo por sí solo, con una memoria que no sabe nada?
3. En un corpus propio y pequeño, ¿una memoria entrenable en una T4 gratuita
   compite con buscar o con meter el corpus entero en contexto?
4. Cuando un hecho cambia, ¿qué responde cada sustrato: el valor nuevo, el viejo
   o una mezcla? ¿Y las conclusiones que dependían del hecho viejo?
5. Ante una pregunta sin respuesta en el corpus, ¿la memoria inventa, y el
   ejecutivo lo adopta?

## Experimento 1 — El brazo que falta (solo API, sin entrenar nada)

Responde a las preguntas 1 y 2. Es el más barato y el que sostiene el artículo.

**Datos.** MuSiQue y NarrativeQA, construidos como en el apéndice D: en MuSiQue,
documentos de evidencia más el mismo número de negativos; en NarrativeQA, los 10
documentos de HippoRAG2 troceados en ventanas de 6.400 palabras con 640 de
solape. BrowseComp-Plus queda como ampliación (sus documentos pasan de 131k
tokens).

(enm. 7-dic) El paper evalúa 293 preguntas de NarrativeQA (75 trozos) y 1.000 de
MuSiQue (5.296 documentos). NarrativeQA va entera (293). MuSiQue usa 300 de las
1.000, elegidas con semilla fija y registradas en `sample.json` antes de la
primera llamada. Hay que comprobar al construir los datos que los 10 documentos
de NarrativeQA son los de HippoRAG2: el texto leído no nombra la fuente.

(enm. 7-dic, 2) Hay dos cambios más, antes de la primera llamada:
- **MuSiQue.** El 2.648 del paper cuenta los párrafos de evidencia una vez por
  cada pregunta que los usa, y solo 1.456 son distintos. Se copia la cuenta al pie
  de la letra: una entrada por mención (2.648, con repetidos) más 2.648 negativos.
  Es una suposición sobre su construcción. Si A pasa la puerta y B no, se repite B
  sin repetidos.
- **Brazo E en NarrativeQA.** Con tres trozos de 6.400 palabras por subpregunta,
  una pregunta llegaba a 3,7 millones de tokens. E busca ahora en pasajes de 500
  palabras sin solape. B mantiene los trozos de 6.400 palabras del paper porque
  sirve para calibrar.

(enm. 7-dic, 3) Tras el piloto de 30 preguntas, antes del experimento completo:
- **Razonamiento del ejecutivo.** OpenRouter servía Gemini-3-Flash sin razonamiento
  (0 tokens). Con razonamiento medio, A pasó de 24,4 a 58,8 en MuSiQue (17
  preguntas). El paper no dice qué usó. Se midió A en MuSiQue con cada nivel:
  apagado 24,4 (30 × 3), bajo 50,0 (30), medio 58,8 (17), alto 60,0 (5), frente
  al 41,80 publicado. Se fija `reasoning.effort = low` para todos los brazos: es el
  nivel que mejor reproduce el A del paper, y genera unas 3,5 veces menos tokens
  que el alto. B queda entre 51 y 65 con cualquier nivel, lejos del 23,20: el
  razonamiento no explica esa diferencia.
- **Brazo B500.** En NarrativeQA, B con k = 9 trozos de 6.400 palabras recibe de
  media el 82 % del libro de la pregunta (el libro entero en 13 de 30). Es fiel al
  paper y se queda. Se añade B500: una pasada con los 9 mejores pasajes de 500
  palabras, los mismos que usa E (unos 6.000 tokens). Permite comparar C y E con
  una búsqueda de tamaño parecido. En MuSiQue los dos corpus coinciden, así que
  B500 no se corre allí.

**Ejecutivo.** Gemini-3-Flash, el del paper, por OpenRouter (nada por Vertex).
Qwen2.5-1.5B sin entrenar (brazos D y F) también por OpenRouter si está servido;
si no, en Kaggle. Juez: Gemini-2.5-Flash-Lite
con acierto binario, como el paper. Tres repeticiones por celda.

(enm. 7-dic) OpenRouter no sirve Qwen2.5-1.5B (catálogo del 7 de diciembre; sí
sirve `google/gemini-3-flash-preview` y `google/gemini-2.5-flash-lite`). Los
brazos D y F corren en Kaggle: el bucle del protocolo se ejecuta en el cuaderno,
con Qwen2.5-1.5B-Instruct local y el ejecutivo llamado por OpenRouter. El mismo
cuaderno sirve después las memorias entrenadas del experimento 2, así que no es
trabajo extra. El piloto empieza con A, B, C y E, que son solo API. El paper
juzga con DeepEval y aquí se usa un prompt directo: es una fuente más de
diferencia en la puerta de calibración. Además, el paper da las cifras de Gemini
con una sola corrida, no con tres.

**Brazos.** Todos menos A y B usan el protocolo de §4.4 reimplementado desde el
texto (presupuestos 1/7/8, temperaturas de la tabla 14, ayudas de la tabla 15).
Solo cambia quién contesta las subpreguntas:

| Brazo | Quién contesta la subpregunta | Para qué |
|---|---|---|
| A | Nadie: libro cerrado | Calibrar contra la tabla 13 |
| B | BM25 top-9, una pasada | Calibrar contra la tabla 2 |
| B500 | BM25 top-9 de pasajes de 500 palabras, una pasada (solo NarrativeQA; enm. 7-dic, 3) | Búsqueda del tamaño de E |
| C | Memoria nula: siempre «no lo sé» | Lo que da el protocolo solo |
| D | Qwen2.5-1.5B **sin entrenar** | Lo que da un modelo pequeño cualquiera |
| E | BM25 top-3, pasajes en crudo | Recuperación con protocolo |
| F | BM25 top-3 → Qwen2.5-1.5B sin entrenar resume | Misma interfaz que MeMo: respuesta corta |
| Ref. | MeMo, cifras publicadas | No se reproduce |

Si hay presupuesto, E y F se repiten con un recuperador denso.

**Puerta de calibración.** A y B tienen que caer cerca de lo publicado (MuSiQue
41,80 y 23,20; NarrativeQA 26,62 y 14,33). Si no, la muestra o el juez difieren y
los brazos C–F no se pueden comparar con las cifras de MeMo: el experimento sigue
valiendo como comparación interna, pero no como réplica.

(enm. 7-dic) «Cerca» se fija así: a ±6 puntos en MuSiQue y a ±5 en NarrativeQA,
con la media de las tres repeticiones. En MuSiQue, con p ≈ 0,42, una muestra de
300 y la del paper de 1.000 en una sola corrida, dos errores típicos de la
diferencia son unos 6,5 puntos. NarrativeQA usa las mismas 293 preguntas, así que
solo queda el ruido entre corridas y el del juez. En el piloto de 30 preguntas la
puerta no se aplica (el error típico pasa de 9 puntos). El piloto solo comprueba
que el arnés funciona, que el juez coincide con una revisión a mano de las 30 y
cuántos tokens se gastan por pregunta.

**Métricas.** Acierto; llamadas y tokens del ejecutivo por pregunta; fracción de
subpreguntas con respuesta «no lo sé»; preguntas en las que el ejecutivo responde
sin usar la memoria.

**Tamaño.** (593 preguntas × ≤17 llamadas × 4 brazos con protocolo + 593 × 2
brazos de una pasada) × 3 repeticiones ≈ 125.000 llamadas cortas como máximo
(enm. 7-dic: 293 + 300 preguntas). Antes del experimento completo se hace un
piloto de 30 preguntas. El gasto se limita con un tope en la propia clave de
OpenRouter y se lee en su endpoint de uso. No se estima a mano.

**Límites que ya se conocen.** Los prompts del protocolo están en el material
suplementario del paper, que no es público: se reescriben. La muestra de 300
preguntas no es la suya. No hay memoria entrenada en este experimento, así que
la comparación con MeMo es entre artículos, no dentro del mismo arnés.

**Predicciones.**
- P1. En MuSiQue, E o F llega al menos al MeMo de 1,5B publicado (59,70).
- P2. En NarrativeQA no: la memoria entrenada conserva ventaja sobre E y F. Es el
  benchmark donde MeMo gana incluso en una pasada.
- P3. C supera a B en los dos benchmarks: un protocolo con memoria vacía rinde
  más que BM25 de una pasada, porque B ya queda por debajo de A.

## Experimento 2 — MeMo a escala de un proyecto real (Kaggle)

Responde a la pregunta 3 y sirve de base para el experimento 3.

**Corpus.** Los artículos en inglés de este blog: 102 documentos, unas 262.000
palabras. Es público, la verdad de referencia la conoce el autor, tiene series
que se citan entre sí y seis avisos reales de corrección o actualización. Además ya hay un
sistema agéntico que lo consulta: el paso 0.4 de la skill `blog-writer` («sus
posiciones publicadas») hace hoy un grep sobre `src/content/blog/en/`.

No se usan las memorias privadas del agente ni el conocimiento del bot DevOps:
son 35 ficheros en un caso y datos de cliente en el otro.

**Preguntas.** Unas 80, escritas a mano antes de generar nada, en cuatro tipos:
un solo artículo; varios artículos; hecho corregido después; sin respuesta en el
corpus.

**Brazos.**

| Brazo | Sustrato |
|---|---|
| G | Corpus entero en contexto, con caché de prefijo |
| H | Agente con grep (lo que hace hoy la skill) |
| I | Protocolo + BM25 (brazo E del experimento 1) |
| J | Protocolo + memoria Qwen2.5-0.5B, fine-tuning completo |
| K | Protocolo + memoria Qwen2.5-1.5B, LoRA (rango 8, como el apéndice O) |
| L | Protocolo + memoria Qwen2.5-1.5B, fine-tuning completo |

L depende de que quepa en una T4 de 16 GB: en «The Forgetting You Don't Measure»
hizo falta un optimizador de 8 bits y lote 1.

**Generación de datos.** Los cinco pasos del algoritmo 1 con un generador por
API. El volumen es la incógnita: el paper saca 1,28 millones de pares de 10
libros. **Piloto obligatorio** con 10 artículos para medir pares por documento y
coste antes de comprometer el corpus entero; si no es asumible, se fija un tope
de pares y se declara como desviación.

**Métricas.** Acierto por tipo de pregunta; coste por consulta; coste fijo
(generación más entrenamiento) y número de consultas que lo amortiza frente a G
y a H.

**Predicción.** P4. A este tamaño G gana en acierto y H en coste;
ninguna memoria entrenada supera a las dos a la vez.

(enm. 8-dic) Decidido tras el experimento 1:
- **Corpus.** El blog, congelado en los 102 artículos en inglés del commit `d87e1080`
  (264.924 palabras). Un corpus de trabajo queda para una réplica posterior.
- **Preguntas.** Las redacta Claude antes de generar ningún par, cada una con la cita
  literal del artículo o los artículos que la responden; el autor revisa una muestra de
  20 y, si encuentra errores, se revisan todas. En las de «sin respuesta», la ausencia se
  comprueba con búsqueda en el corpus.
  Riesgo: el mismo modelo escribe el examen y los pares de entrenamiento, y la memoria
  podría haber visto preguntas casi iguales a las de evaluación, ventaja que grep y BM25
  no tienen. Control: en su revisión, el autor marca las preguntas que suenan «a
  plantilla», y el acierto se da por separado en las marcadas y en las demás. Además se
  mide el solapamiento de cada pregunta con el par de entrenamiento más parecido.
  (enm. 8-dic, 2) La revisión del autor no se hizo como estaba prevista. Comprobar las
  respuestas pide consultar los artículos, que es lo que ya hacen las citas literales; en
  su lugar se revisaron a mano las preguntas que falló el brazo G (corpus entero): en
  ninguna estaba mal la respuesta de referencia. Sobre la plantilla, el autor observó que
  todas tienen la misma forma (un dato concreto dentro de un experimento que la pregunta
  identifica), así que no hay grupo de control: el acierto por marca se sustituye por el
  solapamiento con el par de entrenamiento más parecido, y la forma única se declara como
  limitación. Esa forma explica también el techo de G, H e I: la pregunta trae las palabras
  con que buscar el pasaje.
- **Generador.** `claude -p` con la suscripción, no un generador de pago por API: es el
  modelo que produce los datos, no el que se evalúa. Se declara como desviación del paper,
  que usa Qwen2.5-32B.
- **Grupos del paso 5.** El paper agrupa por documento troceado o por etiquetas humanas.
  Aquí los artículos son cortos (un artículo = un trozo) y los grupos son las series que
  se citan entre sí, fijadas a mano antes del piloto.
- **Lo que el paper no da.** Sus prompts de generación y la plantilla de entrenamiento de
  la memoria están en material suplementario no público: se reescriben a partir de la
  sección 4.1. El paper entrena memorias de 14B; las de 1,5B son una ablación suya.
- **Abstención.** Los prompts del experimento 1 piden adivinar si no se sabe. En el blog,
  todos los brazos (G, H y la síntesis final de I–L) dicen lo mismo: si los documentos no
  tienen la respuesta, contestar «Not in the corpus». Las preguntas sin respuesta tienen
  su propio juez, que da por correcta la abstención y por incorrecta cualquier respuesta
  concreta.
- **Brazo H.** El agente busca con expresiones regulares y lee rangos de líneas, una
  acción por paso, con 16 pasos como máximo (las mismas interacciones que el protocolo) y
  una respuesta forzada al agotarlos.
- **Lote de entrenamiento.** 32 en vez de 256–512: con unos 16.000 pares, el del paper
  daría unos 30 pasos por época. Se guarda una copia por época; la cifra principal es la
  de la tercera, fijada antes de evaluar.

## Experimento 3 — El hecho que deja de ser verdad

Responde a la pregunta 4. Es el que enlaza con la serie de memoria.

**Edición controlada.** Sobre el corpus del experimento 2 (v1) se aplican 40
ediciones que cambian un dato concreto (una cifra, un modelo, una conclusión) en
el artículo que lo contiene: eso es v2. Para cada edición hay dos preguntas:
- **directa**: pide el dato;
- **derivada**: pide algo que otro artículo concluye a partir de ese dato y que
  en v2 ya no se sostiene.

Aparte van los seis avisos reales de corrección del blog, como casos sin construir.

**Brazos de actualización.**

| Brazo | Cómo pasa de v1 a v2 |
|---|---|
| M | Índice BM25 reconstruido solo con v2 |
| N | Índice con v1 **y** v2 (archivo que añade y no borra) |
| O | Memoria reentrenada desde cero con v2 |
| P | Memoria v1 + fine-tuning solo con los pares de los artículos editados |
| Q | Memoria v1 fusionada con una memoria entrenada solo con lo editado (TIES, ρ = 0,3) |

**Codificación de cada respuesta.** Valor nuevo, valor viejo, mezcla de ambos,
«no lo sé», otro error.

**Además.** 40 preguntas de control sobre hechos no editados, para medir cuánto
rompe cada actualización lo que no tocaba.

**Predicciones.**
- P5. P y Q dan el valor nuevo en la pregunta directa más a menudo que en la
  derivada: las reflexiones entre documentos aprendidas con v1 siguen codificando
  el hecho viejo.
- P6. N da más mezclas que M, y aun así menos valor viejo que P y Q.
- P7. Q rompe más controles que P, en línea con la caída de 11–19 puntos del
  paper.

## Experimento 4 — Lo que no está (medida dentro del 2)

Las preguntas sin respuesta del experimento 2 se codifican en dos niveles: qué
contesta la memoria a la subpregunta (se abstiene o inventa) y qué hace el
ejecutivo con ello (lo adopta, lo señala, se abstiene). El protocolo del paper
descarta las respuestas que expresan duda, así que una invención segura pasa.

Predicción. P8. La memoria entrenada inventa más que el modelo base sin
entrenar, porque se ha entrenado a contestar siempre.

## Abierto: otros corpus de trabajo

El corpus del blog se eligió porque es el único accesible desde la sesión en que
se escribió este diseño. Los experimentos 2–4 no dependen de él: valen para
cualquier corpus con preguntas de referencia. Queda abierto repetirlos sobre
proyectos de trabajo desde una sesión que sí tenga acceso. Qué cambia en ese caso:

- **Dónde se entrena.** Datos de cliente no van a Kaggle ni a un generador por
  API sin permiso; hay que decidir cómputo y generador antes del piloto.
- **Preguntas de referencia.** Si el proyecto ya tiene casos resueltos con su
  resolución humana, son mejores que preguntas escritas a propósito.
- **Experimento 3 sin construir ediciones.** Un proyecto vivo ya tiene hechos que
  cambiaron (v1 = el archivo hasta una fecha, v2 = hasta hoy), y el sistema de
  memoria que ya existe, con candidatos, promoción y caducidad, pasa a ser un
  brazo más.
- **Publicación.** Las cifras se pueden contar; el corpus y los nombres, no.

(enm. 7-dic) Hay candidatos de trabajo identificados, y la lista está fuera de
este repo porque el repo es público. Son de tres tipos: una base documental
interna con historial de git y decisiones que retiran o sustituyen a otras (v1 y
v2 salen del historial, sin construir ediciones), memorias de agente con
promoción y caducidad, y tickets resueltos con su resolución humana. Todavía no
se ha elegido ninguno. La decisión llega después del experimento 1 y no lo
bloquea. Si se elige uno, el blog sigue siendo el corpus público del artículo y
el de trabajo se añade como réplica, de la que solo se publican cifras. Antes de
generar datos con un corpus de trabajo hay que decidir qué generador y qué
cómputo pueden verlo.

## Orden y puertas

1. Experimento 1, piloto de 30 preguntas y puerta de calibración.
2. Experimento 1 completo. Con esto ya hay artículo.
3. Experimento 2, piloto de generación con 10 artículos.
4. Experimentos 2 y 4.
5. Experimento 3.

## Con qué enlaza

| Trabajo previo | Qué midió | Qué añade esto |
|---|---|---|
| [The Memory That Was True](../../src/content/blog/en/the-memory-that-was-true.md) | 3 de 35 memorias caducadas; ninguna era falsa al escribirse | Una memoria en pesos no tiene fichero que auditar ni fecha que caduque (exp. 3) |
| [When the Fact Stops Being True](../../src/content/blog/en/when-the-fact-stops-being-true.md) y [Explicit State Doesn't Forget](../../src/content/blog/en/explicit-state-misremembers.md) | Corrección retroactiva: estado explícito frente a transcripción | La misma sonda de corrección, ahora sobre pesos frente a índice (exp. 3) |
| `compact-or-look-it-up` (programado el 11 de diciembre) | Buscar solo sirve si el agente sabe que hay algo que buscar | El protocolo de MeMo es una forma de obligar a preguntar (exp. 1, brazo E) |
| [Why Prompt Caching Only Keeps the Beginning](../../src/content/blog/en/why-only-the-prefix-is-cached.md) | Reusar una lectura vieja falla cuando el texto posterior depende de lo editado (180 de 189) | El mismo fallo en reflexiones entre documentos (P5). Cartridges, baseline del paper, es una caché KV entrenada |
| [The Forgetting You Don't Measure](../../src/content/blog/en/forgetting-you-dont-measure.md) | Fine-tuning completo frente a LoRA en Qwen2.5-0.5B y 1.5B en una T4 | Arnés de entrenamiento reutilizable; aquí LoRA es la opción que pierde (exp. 2) |
| [The Subagent Said So](../../src/content/blog/en/the-subagent-said-so.md) | El padre adopta el informe de un subagente sin comprobar | La memoria es un subagente sin procedencia (exp. 4) |
| [Beyond RAG: Recursive Language Model](../../src/content/blog/en/recursive-language-models-prototype.md) | Corpus fuera del prompt, consultado con herramientas | El brazo H es la misma idea |

## Artículo: tesis candidata

Sujeta al resultado del experimento 1; si P1 falla, la tesis cambia.

> El paper compara una memoria a la que se le pueden hacer dieciséis preguntas
> con un buscador al que solo se le hace una. Antes de entrenar un modelo para
> recordar, hay que darle la conversación al buscador.

Segunda pieza posible, con los experimentos 2–4: una memoria en pesos no se
puede auditar, caducar ni corregir a trozos, que es justo lo que las memorias de
agente necesitan.

## Implementación

- Todas las llamadas por OpenRouter, con el transporte `openai` de
  `experiments/subagent-trust/transport.py`. Se anota el proveedor que sirve
  cada modelo, porque OpenRouter puede enrutar el mismo nombre a varios.
  (enm. 7-dic) El `models.json` de `subagent-trust` solo tiene un endpoint de
  ejemplo. Aquí va uno propio con `https://openrouter.ai/api/v1/chat/completions`
  y una clave fuera del repo (`key_file`), con tope de gasto.
- BM25 con `rank_bm25`; el recuperador denso es opcional.
- Protocolo: un `protocol.py` con la interfaz `answer(subquery) -> str`, de modo
  que cada brazo es una implementación distinta de la memoria.
- Entrenamiento: cuaderno de Kaggle, partiendo del arnés de
  `language-world-model-forgetting`.
- `run.py` que salta las celdas ya medidas, como en los experimentos anteriores.
