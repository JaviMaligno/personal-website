---
title: "La memoria aprendió la forma, no el dato"
description: "Un paper reciente entrena un modelo pequeño para que sea la memoria de un agente. Lo rehíce sobre mi propio blog y probé el brazo que el paper deja fuera: el protocolo que rodea a la memoria hace casi todo el trabajo, una memoria en pesos recuerda un dato de cada cuatro e inventa el resto, y cuando un dato cambia, reentrenar no borra el viejo."
pubDate: 2027-01-08
tags: ["IA", "Agentes", "Memoria", "Fine-Tuning", "Evaluación"]
lang: es
translationKey: memory-learns-the-shape
heroImage: "/blog/memory-learns-the-shape.png"
repoUrl: https://github.com/JaviMaligno/personal-website/tree/main/experiments/memory-as-a-model
---

<style>
.mm-fig { margin: 2rem 0; }
.mm-fig svg { width: 100%; height: auto; background: #1a1a24; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; }
.mm-fig figcaption { margin-top: 0.6rem; font-size: 0.9rem; color: #94a3b8; line-height: 1.5; }
table td:first-child, table td:first-child code { white-space: nowrap; word-break: keep-all; }
table td:not(:first-child), table th:not(:first-child) { white-space: normal !important; }
</style>

Un agente que trabaja meses en un proyecto tiene que recordar cosas que ya no le caben en el contexto: decisiones, cifras, lo que cambió la semana pasada. Las respuestas habituales son buscar en los documentos cuando hace falta o llevar notas. En mayo, un equipo propuso una tercera: entrenar un modelo pequeño con los documentos y que el agente le pregunte, como le preguntaría a un compañero que se lo ha leído todo.

El paper es [MeMo: Memory as a Model](https://arxiv.org/abs/2605.15156) (Quek et al., 2026). Un modelo grande, el **ejecutivo**, no ve nunca los documentos. Le hace a un modelo pequeño ajustado, la **memoria**, hasta 16 subpreguntas en tres etapas (anclar el tema, identificar la entidad, encontrar la respuesta) y compone la respuesta final con lo que le contesta. La memoria aprende los documentos a partir de pares pregunta-respuesta sintéticos que un modelo generador destila de ellos. En tres benchmarks gana a los baselines de recuperación.

Ya he escrito sobre [memorias que eran ciertas al escribirse y caducaron solas](/es/blog/the-memory-that-was-true) y sobre [si un agente debe compactar su historial o buscar en él](/es/blog/compact-or-look-it-up). Una memoria en pesos es el extremo de esa línea: nada que buscar, nada que leer, los datos están en los parámetros. Así que la rehíce y le hice las preguntas que importan para la memoria de un agente.

## Lo que ya dicen las tablas del propio paper

**A los baselines de recuperación no les dan el protocolo.** Recuperan una vez y responden; MeMo conversa con su memoria hasta 16 turnos. La ablación del propio paper (apéndice J.2) ejecuta MeMo en una sola pasada, y ahí la memoria en pesos pierde contra los buscadores por 18 a 24 puntos en BrowseComp-Plus (32,6 frente a 50,7 y 56,1). Ningún brazo ejecuta la recuperación con el mismo protocolo de varios turnos, así que el paper no puede decir cuánto de la ventaja es la memoria y cuánto la conversación.

**Con Gemini de ejecutivo, varios baselines rinden menos que no recuperar nada.** En NarrativeQA el ejecutivo solo, sin documentos, saca 26,6; con pasajes de BM25, 14,3; con MeMo, 53,6. El protocolo deja además que el ejecutivo decida no usar la memoria, así que parte de la diferencia puede ser que el ejecutivo conserva lo que ya sabe.

Esas dos lecturas fijan los experimentos: el brazo que el paper deja fuera, una memoria sobre un corpus real mío, qué dice la memoria cuando la respuesta no está, y qué pasa cuando un dato cambia.

## El brazo que faltaba

**Ejecuté el protocolo con un índice de palabras clave como memoria, y ganó a todos los demás brazos que ejecuté.** El mismo ejecutivo que el paper (Gemini-3-Flash) y los mismos dos benchmarks públicos: MuSiQue, preguntas de varios saltos sobre párrafos de Wikipedia, y NarrativeQA, preguntas sobre libros enteros. Tres corridas de 300 y 293 preguntas, juzgadas por Gemini-3.1-Flash-Lite, un modelo más pequeño de la misma familia, contra las respuestas de referencia.

<figure class="mm-fig">
<svg viewBox="0 0 600 538" role="img" aria-label="En MuSiQue y NarrativeQA el protocolo de varios turnos sobre pasajes de BM25 (E) es el que más acierta; el protocolo con una memoria vacía o sin entrenar (C, D) saca más o menos lo mismo que el libro cerrado (A)." style="width:100%;height:auto;font-family:Inter,system-ui,sans-serif">
<rect width="600" height="538" fill="#1a1a24" rx="8"/>
<text x="20" y="26" fill="#94a3b8" font-size="17" text-anchor="start" font-weight="normal">Acierto (%), media de 3 corridas</text>
<text x="20" y="56" fill="#e2e8f0" font-size="18" text-anchor="start" font-weight="normal">A libro cerrado</text>
<rect x="20" y="64" width="239.2" height="17" fill="#64748b" rx="2"/>
<text x="267.23" y="79" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">50,9</text>
<rect x="20" y="85" width="212.4" height="17" fill="#94a3b8" rx="2"/>
<text x="240.44" y="100" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">45,2</text>
<text x="20" y="134" fill="#e2e8f0" font-size="18" text-anchor="start" font-weight="normal">B BM25, una pasada</text>
<rect x="20" y="142" width="292.3" height="17" fill="#64748b" rx="2"/>
<text x="320.34" y="157" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">62,2</text>
<rect x="20" y="163" width="302.2" height="17" fill="#94a3b8" rx="2"/>
<text x="330.21" y="178" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">64,3</text>
<text x="20" y="212" fill="#e2e8f0" font-size="18" text-anchor="start" font-weight="normal">C protocolo, memoria vacía</text>
<rect x="20" y="220" width="228.4" height="17" fill="#64748b" rx="2"/>
<text x="256.41999999999996" y="235" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">48,6</text>
<rect x="20" y="241" width="225.1" height="17" fill="#94a3b8" rx="2"/>
<text x="253.13" y="256" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">47,9</text>
<text x="20" y="290" fill="#e2e8f0" font-size="18" text-anchor="start" font-weight="normal">D protocolo, 1,5B sin entrenar</text>
<rect x="20" y="298" width="222.8" height="17" fill="#64748b" rx="2"/>
<text x="250.78" y="313" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">47,4</text>
<rect x="20" y="319" width="224.2" height="17" fill="#94a3b8" rx="2"/>
<text x="252.19" y="334" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">47,7</text>
<text x="20" y="368" fill="#e2e8f0" font-size="18" text-anchor="start" font-weight="normal">F protocolo, BM25 leído por el 1,5B</text>
<rect x="20" y="376" width="300.3" height="17" fill="#64748b" rx="2"/>
<text x="328.33" y="391" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">63,9</text>
<rect x="20" y="397" width="242.1" height="17" fill="#94a3b8" rx="2"/>
<text x="270.05" y="412" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">51,5</text>
<text x="20" y="446" fill="#5eead4" font-size="18" text-anchor="start" font-weight="bold">E protocolo, pasajes de BM25</text>
<rect x="20" y="454" width="326.2" height="17" fill="#2dd4bf" rx="2"/>
<text x="354.18000000000006" y="469" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">69,4</text>
<rect x="20" y="475" width="325.7" height="17" fill="#5eead4" rx="2"/>
<text x="353.71" y="490" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">69,3</text>
<rect x="20" y="508" width="14" height="14" fill="#64748b"/><text x="40" y="521" fill="#94a3b8" font-size="16" text-anchor="start" font-weight="normal">MuSiQue</text>
<rect x="127" y="508" width="14" height="14" fill="#94a3b8"/><text x="147" y="521" fill="#94a3b8" font-size="16" text-anchor="start" font-weight="normal">NarrativeQA</text>
</svg>
<figcaption>El protocolo sobre pasajes de BM25 (E) es el mejor brazo en los dos benchmarks. Con una memoria vacía que siempre dice «no lo sé» (C), o con un 1,5B sin entrenar (D), el protocolo saca más o menos lo que el ejecutivo sabe solo (A).</figcaption>
</figure>

Tres cosas de esa gráfica:

- **El protocolo sobre BM25 (E) gana:** 69,4 en MuSiQue y 69,3 en NarrativeQA. En NarrativeQA supera por 20 puntos a una sola pasada sobre los mismos pasajes de 500 palabras (49,6). Varias consultas dirigidas, cada una elegida tras leer la respuesta anterior, valen eso antes de entrenar nada.
- **El protocolo solo no aporta nada.** Con una memoria que siempre contesta «no lo sé», o con Qwen2.5-1.5B sin entrenar, la nota se queda en lo que sabe el ejecutivo (A, entre 45 y 51). El protocolo es una forma de preguntar; necesita algo que sepa.
- **Poner un modelo pequeño entre los pasajes y el ejecutivo cuesta acierto.** Cuando el 1,5B sin entrenar lee los mismos tres pasajes y responde en una línea (F), pierde 5,5 puntos en MuSiQue y 17,8 en NarrativeQA, donde la respuesta a menudo hay que montarla a partir de una narración. Eso sí, ahorra entre el 40 y el 80 % de los tokens del ejecutivo.

Un aviso sobre esta parte. Mis notas a libro cerrado y de una sola pasada salieron muy por encima de las del paper (50,9 frente a 41,8 en MuSiQue a libro cerrado; 62,2 frente a 23,2 con BM25), así que mi arnés no es el suyo, y no comparo estas cifras con las publicadas de MeMo. Son una comparación dentro de un mismo arnés, que es lo que necesita el brazo que faltaba.

## Una memoria de mi propio blog

**En mi blog, todos los brazos que leen el texto aciertan por encima del 90 %; la mejor memoria entrenada, el 23 %.** El corpus son los 102 artículos en inglés de esta web, 265.000 palabras. Escribí 80 preguntas, cada una con la cita del artículo que la responde: 30 sobre un artículo, 20 que necesitan varios, 15 sobre un dato que un artículo posterior corrigió y 15 cuya respuesta no está en el blog.

Las memorias siguen la receta del paper a la escala que cabe en una GPU gratuita. Claude (Sonnet 5.5) generó 15.320 pares pregunta-respuesta en los cinco pasos del paper, una quinta parte cruzando dos artículos, y ajusté Qwen2.5 con ellos durante tres épocas en las T4 gratuitas de Kaggle: un modelo de 0,5B (J), uno de 1,5B (L) y el de 1,5B con un adaptador LoRA (K). Entrenar L llevó 5 h 40 min. Las memorias del paper son de 14B y sus conjuntos de pares son unas 50 veces más densos por palabra, así que la mía es el extremo pequeño de la idea, el tamaño que tendría la memoria de un agente sobre un proyecto.

Los brazos que leen el texto: el blog entero en el contexto del ejecutivo (G, que cuesta 518.000 tokens de prompt por pregunta), un agente con grep que lee rangos de líneas (H, lo que hace hoy mi propio agente de escritura del blog) y el protocolo sobre BM25 (I).

<figure class="mm-fig">
<svg viewBox="0 0 600 694" role="img" aria-label="Todos los brazos que leen el texto aciertan por encima del 88 por ciento. Las memorias entrenadas aciertan como mucho el 28 por ciento de las preguntas con respuesta y casi nunca dicen que no lo saben; el modelo de 1,5B sin entrenar se abstiene." style="width:100%;height:auto;font-family:Inter,system-ui,sans-serif">
<rect width="600" height="694" fill="#1a1a24" rx="8"/>
<text x="20" y="26" fill="#94a3b8" font-size="17" text-anchor="start" font-weight="normal">Acierto (%) en mi blog</text>
<text x="20" y="56" fill="#e2e8f0" font-size="18" text-anchor="start" font-weight="normal">G blog entero en contexto</text>
<rect x="20" y="64" width="465.3" height="17" fill="#2dd4bf" rx="2"/>
<text x="493.3" y="79" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">99,0</text>
<rect x="20" y="85" width="459.7" height="17" fill="#f59e0b" rx="2"/>
<text x="487.66" y="100" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">97,8</text>
<text x="20" y="134" fill="#e2e8f0" font-size="18" text-anchor="start" font-weight="normal">I protocolo + BM25</text>
<rect x="20" y="142" width="438.5" height="17" fill="#2dd4bf" rx="2"/>
<text x="466.51" y="157" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">93,3</text>
<rect x="20" y="163" width="459.7" height="17" fill="#f59e0b" rx="2"/>
<text x="487.66" y="178" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">97,8</text>
<text x="20" y="212" fill="#e2e8f0" font-size="18" text-anchor="start" font-weight="normal">H agente con grep</text>
<rect x="20" y="220" width="436.2" height="17" fill="#2dd4bf" rx="2"/>
<text x="464.16" y="235" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">92,8</text>
<rect x="20" y="241" width="407.5" height="17" fill="#f59e0b" rx="2"/>
<text x="435.49" y="256" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">86,7</text>
<text x="20" y="290" fill="#fbbf24" font-size="18" text-anchor="start" font-weight="bold">L memoria 1,5B, entrenada</text>
<rect x="20" y="298" width="133.5" height="17" fill="#2dd4bf" rx="2"/>
<text x="161.48" y="313" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">28,4</text>
<rect x="20" y="319" width="10.3" height="17" fill="#f59e0b" rx="2"/>
<text x="38.34" y="334" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">2,2</text>
<text x="20" y="368" fill="#fbbf24" font-size="18" text-anchor="start" font-weight="bold">J memoria 0,5B, entrenada</text>
<rect x="20" y="376" width="77.1" height="17" fill="#2dd4bf" rx="2"/>
<text x="105.07999999999998" y="391" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">16,4</text>
<rect x="20" y="397" width="41.8" height="17" fill="#f59e0b" rx="2"/>
<text x="69.83" y="412" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">8,9</text>
<text x="20" y="446" fill="#fbbf24" font-size="18" text-anchor="start" font-weight="bold">K memoria 1,5B, LoRA</text>
<rect x="20" y="454" width="36.2" height="17" fill="#2dd4bf" rx="2"/>
<text x="64.19" y="469" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">7,7</text>
<rect x="20" y="475" width="31.5" height="17" fill="#f59e0b" rx="2"/>
<text x="59.489999999999995" y="490" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">6,7</text>
<text x="20" y="524" fill="#fbbf24" font-size="18" text-anchor="start" font-weight="bold">L0 el mismo 1,5B, sin entrenar</text>
<rect x="20" y="532" width="7.0" height="17" fill="#2dd4bf" rx="2"/>
<text x="35.05" y="547" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">1,5</text>
<rect x="20" y="553" width="438.5" height="17" fill="#f59e0b" rx="2"/>
<text x="466.51" y="568" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">93,3</text>
<text x="20" y="602" fill="#fbbf24" font-size="18" text-anchor="start" font-weight="bold">J0 el mismo 0,5B, sin entrenar</text>
<rect x="20" y="610" width="12.2" height="17" fill="#2dd4bf" rx="2"/>
<text x="40.22" y="625" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">2,6</text>
<rect x="20" y="631" width="31.5" height="17" fill="#f59e0b" rx="2"/>
<text x="59.489999999999995" y="646" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">6,7</text>
<rect x="20" y="664" width="14" height="14" fill="#2dd4bf"/><text x="40" y="677" fill="#94a3b8" font-size="16" text-anchor="start" font-weight="normal">con respuesta (65)</text>
<rect x="298" y="664" width="14" height="14" fill="#f59e0b"/><text x="318" y="677" fill="#94a3b8" font-size="16" text-anchor="start" font-weight="normal">sin respuesta (15)</text>
</svg>
<figcaption>Los brazos que leen el texto lo aciertan casi todo. Las memorias entrenadas aciertan como mucho el 28 % de las preguntas que tienen respuesta, y casi nunca dicen que no lo saben. Sin entrenar, el mismo modelo de 1,5B se abstiene en el 93 % de las preguntas sin respuesta y no acierta casi ninguna de las demás.</figcaption>
</figure>

**La memoria aprende la forma de la respuesta, no el valor.** Comprobé si los datos estaban siquiera en el conjunto de entrenamiento. Para 51 de las 65 preguntas con respuesta, algún par de entrenamiento lleva la respuesta exacta, y en esas L acierta el 33 %: incluso entrenada con el dato, lo recuerda una vez de cada tres. Un fallo típico: un artículo cuenta que un error con la clave de las notificaciones push costó 53 días. L se entrenó con el par «How many days of broken push notifications did the VAPID key newline bug cost? → 53 days». Preguntada en las tres corridas, contestó 43, 49 y 19 días. Que la respuesta es un número de días es la forma que se quedó; el valor es lo que perdió.

La pérdida de entrenamiento dice lo mismo desde el otro lado: la de L baja a escalones en cada época, 2,0, 1,0, 0,4, la curva de un modelo que memoriza sus pares. Los memorizó lo bastante para reproducir su forma y no lo bastante para reproducir su contenido cuando la pregunta llega con otras palabras.

## Cuando la respuesta no está

**Las memorias entrenadas inventan una respuesta a casi cualquier pregunta sobre algo que el blog no dice, y el ejecutivo se la cree.** En las 15 preguntas sin respuesta, las memorias entrenadas dijeron «no está en el corpus» a entre el 0 y el 0,7 % de las subpreguntas del ejecutivo. En 41 a 44 de las 45 casillas de cada memoria, la respuesta final se construyó con lo que la memoria inventó, y ninguna lo matizó. El protocolo tiene un filtro que descarta las respuestas que expresan duda; con estas memorias no tuvo nada que filtrar.

Los modelos sin entrenar enseñan de dónde viene. Qwen 1,5B antes de entrenar dice que no lo sabe al 99 % de las subpreguntas sobre mi blog, así que el ejecutivo sigue preguntando y al final se abstiene: 93 % de acierto en las preguntas sin respuesta y 1,5 % en las demás. El entrenamiento mueve las dos cifras a la vez. En casillas, añade 52 respuestas correctas en las preguntas con respuesta (de 3 de 195 a 55 de 194; una casilla se perdió por un error de red) y pierde 41 abstenciones correctas (de 42 a 1 de 45). Entrenada solo con preguntas que tienen respuesta, la memoria aprende que toda pregunta la tiene.

## Cuando un dato deja de ser cierto

**Reconstruir el índice actualiza el dato; ninguna de las formas de actualizar la memoria lo hace de forma fiable.** Para esta parte cambié datos del blog: 50 ediciones controladas de una cifra, un nombre de modelo o una conclusión en el artículo que la contiene, lo que da una segunda versión del corpus. Analicé las 23 ediciones cuyo valor viejo recordaba la memoria de 1,5B antes de actualizarla, para que «da el valor viejo» signifique que la actualización falló y no que la memoria nunca lo supo. Después, cinco formas de pasar de la versión vieja a la nueva:

| Brazo | Cómo pasa a la versión nueva |
|---|---|
| M | Índice BM25 reconstruido con el texto nuevo |
| N | Índice que añade el texto nuevo y conserva el viejo (un archivo) |
| O | Memoria reentrenada desde cero con el texto nuevo |
| P | Memoria vieja ajustada con los pares de los artículos editados |
| Q | Memoria vieja fusionada con una memoria de los artículos editados (TIES, el método del paper) |

Cada respuesta se codificó como valor nuevo, valor viejo, los dos, «no lo sé» u otro valor, con un juez que veía los dos valores como A y B en orden aleatorio y no sabía cuál era el nuevo. Revisé a mano 24 de sus códigos; los 24 estaban bien.

<figure class="mm-fig">
<svg viewBox="0 0 600 376" role="img" aria-label="Tras la actualización, el índice rehecho con el texto nuevo da el valor nuevo el 93 por ciento de las veces y conserva los controles; cada memoria en pesos lo da entre el 19 y el 56 por ciento, mantiene el viejo hasta en el 44 por ciento y pierde acierto en datos que ninguna edición tocó." style="width:100%;height:auto;font-family:Inter,system-ui,sans-serif">
<rect width="600" height="376" fill="#1a1a24" rx="8"/>
<text x="20" y="26" fill="#94a3b8" font-size="17" text-anchor="start" font-weight="normal">Pregunta directa sobre un dato editado (%)</text>
<text x="580" y="26" fill="#94a3b8" font-size="15" text-anchor="end" font-weight="normal">controles</text>
<text x="20" y="56" fill="#e2e8f0" font-size="18" text-anchor="start" font-weight="normal">M índice rehecho con v2</text>
<rect x="20.0" y="64" width="408.3" height="24" fill="#2dd4bf"/>
<text x="224.16" y="82" fill="#1a1a24" font-size="15" text-anchor="middle" font-weight="bold">93</text>
<rect x="428.3" y="64" width="18.9" height="24" fill="#f59e0b"/>
<rect x="447.2" y="64" width="12.8" height="24" fill="#64748b"/>
<text x="580" y="82" fill="#e2e8f0" font-size="17" text-anchor="end" font-weight="normal">97%</text>
<text x="20" y="116" fill="#e2e8f0" font-size="18" text-anchor="start" font-weight="normal">N índice de v1 + v2</text>
<rect x="20.0" y="124" width="191.4" height="24" fill="#2dd4bf"/>
<text x="115.7" y="142" fill="#1a1a24" font-size="15" text-anchor="middle" font-weight="bold">44</text>
<rect x="211.4" y="124" width="76.6" height="24" fill="#f59e0b"/>
<text x="249.68" y="142" fill="#1a1a24" font-size="15" text-anchor="middle" font-weight="bold">17</text>
<rect x="288.0" y="124" width="108.2" height="24" fill="#e2e8f0"/>
<text x="342.08" y="142" fill="#1a1a24" font-size="15" text-anchor="middle" font-weight="bold">25</text>
<rect x="396.2" y="124" width="51.0" height="24" fill="#94a3b8"/>
<text x="421.71999999999997" y="142" fill="#1a1a24" font-size="15" text-anchor="middle" font-weight="bold">12</text>
<rect x="447.2" y="124" width="12.8" height="24" fill="#64748b"/>
<text x="580" y="142" fill="#e2e8f0" font-size="17" text-anchor="end" font-weight="normal">97%</text>
<text x="20" y="176" fill="#e2e8f0" font-size="18" text-anchor="start" font-weight="normal">O memoria reentrenada con v2</text>
<rect x="20.0" y="184" width="184.8" height="24" fill="#2dd4bf"/>
<text x="112.4" y="202" fill="#1a1a24" font-size="15" text-anchor="middle" font-weight="bold">42</text>
<rect x="204.8" y="184" width="76.6" height="24" fill="#f59e0b"/>
<text x="243.08" y="202" fill="#1a1a24" font-size="15" text-anchor="middle" font-weight="bold">17</text>
<rect x="281.4" y="184" width="25.5" height="24" fill="#94a3b8"/>
<rect x="306.9" y="184" width="153.1" height="24" fill="#64748b"/>
<text x="383.44" y="202" fill="#1a1a24" font-size="15" text-anchor="middle" font-weight="bold">35</text>
<text x="580" y="202" fill="#e2e8f0" font-size="17" text-anchor="end" font-weight="normal">42%</text>
<text x="20" y="236" fill="#e2e8f0" font-size="18" text-anchor="start" font-weight="normal">P memoria + pares editados</text>
<rect x="20.0" y="244" width="248.6" height="24" fill="#2dd4bf"/>
<text x="144.3" y="262" fill="#1a1a24" font-size="15" text-anchor="middle" font-weight="bold">56</text>
<rect x="268.6" y="244" width="89.3" height="24" fill="#f59e0b"/>
<text x="313.26" y="262" fill="#1a1a24" font-size="15" text-anchor="middle" font-weight="bold">20</text>
<rect x="357.9" y="244" width="6.2" height="24" fill="#e2e8f0"/>
<rect x="364.1" y="244" width="95.5" height="24" fill="#64748b"/>
<text x="411.82000000000005" y="262" fill="#1a1a24" font-size="15" text-anchor="middle" font-weight="bold">22</text>
<text x="580" y="262" fill="#e2e8f0" font-size="17" text-anchor="end" font-weight="normal">29%</text>
<text x="20" y="296" fill="#e2e8f0" font-size="18" text-anchor="start" font-weight="normal">Q memoria fusionada (TIES)</text>
<rect x="20.0" y="304" width="82.7" height="24" fill="#2dd4bf"/>
<text x="61.36" y="322" fill="#1a1a24" font-size="15" text-anchor="middle" font-weight="bold">19</text>
<rect x="102.7" y="304" width="191.4" height="24" fill="#f59e0b"/>
<text x="198.42000000000002" y="322" fill="#1a1a24" font-size="15" text-anchor="middle" font-weight="bold">44</text>
<rect x="294.1" y="304" width="18.9" height="24" fill="#94a3b8"/>
<rect x="313.0" y="304" width="146.5" height="24" fill="#64748b"/>
<text x="386.3" y="322" fill="#1a1a24" font-size="15" text-anchor="middle" font-weight="bold">33</text>
<text x="580" y="322" fill="#e2e8f0" font-size="17" text-anchor="end" font-weight="normal">29%</text>
<rect x="20" y="344" width="14" height="14" fill="#2dd4bf"/><text x="40" y="357" fill="#94a3b8" font-size="16" text-anchor="start" font-weight="normal">valor nuevo</text>
<rect x="138.5" y="344" width="14" height="14" fill="#f59e0b"/><text x="158.5" y="357" fill="#94a3b8" font-size="16" text-anchor="start" font-weight="normal">valor viejo</text>
<rect x="257.0" y="344" width="14" height="14" fill="#e2e8f0"/><text x="277.0" y="357" fill="#94a3b8" font-size="16" text-anchor="start" font-weight="normal">los dos</text>
<rect x="333.0" y="344" width="14" height="14" fill="#94a3b8"/><text x="353.0" y="357" fill="#94a3b8" font-size="16" text-anchor="start" font-weight="normal">no lo sé</text>
<rect x="460.0" y="344" width="14" height="14" fill="#64748b"/><text x="480.0" y="357" fill="#94a3b8" font-size="16" text-anchor="start" font-weight="normal">otro valor</text>
</svg>
<figcaption>Al preguntar por un dato editado, el índice reconstruido da el valor nuevo el 93 % de las veces. Las memorias lo dan entre el 19 y el 56 % y mantienen el viejo hasta en el 44 %. A la derecha, el acierto en datos que ninguna edición tocó: el índice lo conserva; cada actualización de la memoria pierde algo.</figcaption>
</figure>

- **El archivo (N) mezcla.** Con las dos versiones en el índice, una cuarta parte de las respuestas da los dos valores. Es el fallo honrado: el ejecutivo ve la contradicción y la cuenta.
- **Reentrenar desde cero (O) aún da el valor viejo el 17 % de las veces**, y un tercio de sus respuestas son otro valor. Nunca vio la versión vieja, así que no son recuerdos de ella: la mayoría de las respuestas codificadas como viejas son un simple «No» a una pregunta de sí o no cuya respuesta vieja resultaba ser no.
- **Ajustar con los artículos editados (P) es la mejor actualización de la memoria**: 56 % nuevo, 20 % viejo. También pierde 8 puntos en los datos que nada tocó (29 frente al 37 de la memoria vieja en las mismas 24 preguntas de control).
- **La fusión (Q) mantiene sobre todo el valor viejo**: 44 % viejo, 19 % nuevo. Es el método que usa el paper para añadir documentos, y aquí es el que menos actualiza.

Las 23 ediciones son las que la memoria sabía antes de actualizarla, lo que hace la prueba exigente. Sobre las 50 ediciones el orden es el mismo: el índice reconstruido da el valor nuevo el 93 % de las veces y la mejor actualización de la memoria, el 49 %.

**La fusión mantiene el valor viejo porque la memoria vieja pesa más.** TIES trabaja con el cambio de cada memoria respecto al modelo base: se queda con el 30 % mayor de cada cambio y, donde los dos discrepan en el signo, se pone del lado del que suma más. Medí los dos cambios sobre los 1.500 millones de pesos. El de la memoria vieja es 1,38 veces mayor que el de la memoria de las ediciones, y donde los dos discrepan tras el recorte, la fusión se pone del lado de la memoria vieja el 83 % de las veces. Para comprobar la causa, repetí la misma fusión con los dos cambios escalados al mismo tamaño, tensor a tensor. Dio el valor nuevo el 30 % de las veces en lugar del 19 %, y el viejo el 26 % en lugar del 44 %, y lo pagó en los datos no tocados, que cayeron al 19 %. Igualar los pesos mueve la balanza; no convierte la fusión en una actualización.

Antes de ejecutarlo había predicho que la fusión rompería los datos no tocados más que el ajuste, como pasa en el paper, donde su fusión pierde entre 11 y 19 puntos. No fue así: P y Q pierden 8 puntos frente a la memoria vieja y acaban en las mismas 21 de 72. También había predicho que la actualización llegaría a la pregunta directa más a menudo que a una pregunta que pide el dato a través de otro artículo. En las 7 ediciones que tienen las dos, así es (P 16 frente a 14 de 21, Q 7 frente a 3), pero con 7 ediciones eso es una dirección, no un resultado.

## Con qué me quedo

**En un corpus del tamaño de un proyecto, una memoria en pesos es la herramienta equivocada, y el protocolo es la parte que merece la pena conservar.** La conversación de varios turnos en la que el ejecutivo decide qué preguntar después es lo que subió a un BM25 corriente de 50 a 69 en NarrativeQA. La memoria entrenada no aportó nada que un índice de búsqueda no haga mejor, y se llevó lo que más necesita la memoria de un agente: decir cuándo no lo sabe.

Tres cosas que el experimento no demuestra. Mis memorias son de 1,5B, no de 14B; los mejores resultados del paper salen de las grandes y de conjuntos de pares mucho más densos, así que una memoria más grande puede recordar más. Mis preguntas tienen todas la misma forma, un dato concreto dentro de un experimento que la pregunta identifica, lo que favorece a cualquier brazo que pueda buscar las palabras de la pregunta. Y Claude escribió tanto las preguntas como los pares de entrenamiento, así que la memoria tuvo todas las ocasiones de haber visto algo parecido al examen, lo que hace su 23 % todavía más difícil de disculpar.

[TODO-REPLICA: réplica sobre un corpus de trabajo con preguntas de respuesta humana, pendiente.]

Donde los documentos caben en un índice, ese es su sitio, con un protocolo que deje al modelo seguir preguntando. Una memoria en pesos tendría que recordar, abstenerse y actualizarse antes de poder sustituirlo, y aquí no hizo ninguna de las tres.

---

*Código, preguntas, prompts y resultados por casilla: [experiments/memory-as-a-model](https://github.com/JaviMaligno/personal-website/tree/main/experiments/memory-as-a-model). El diseño, con las predicciones fijadas antes de la primera llamada, está en `DESIGN.md`; todo lo que se ejecutó, incluido lo que salió mal, en `NOTES.md`.*
