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
<svg viewBox="0 0 600 338" role="img" aria-label="En MuSiQue y NarrativeQA el protocolo de varios turnos sobre pasajes de BM25 (E) es el que más acierta; el protocolo con una memoria vacía o sin entrenar (C, D) saca más o menos lo mismo que el libro cerrado (A)." style="width:100%;height:auto;font-family:Inter,system-ui,sans-serif">
<rect width="600" height="338" fill="#1a1a24" rx="8"/>
<text x="20" y="24" fill="#94a3b8" font-size="12" text-anchor="start" font-weight="normal">Acierto (%), media de 3 corridas</text>
<text x="20" y="59" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">A libro cerrado</text>
<rect x="230" y="44" width="168.0" height="13" fill="#64748b" rx="2"/>
<text x="403.97" y="55" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">50,9</text>
<rect x="230" y="61" width="149.2" height="13" fill="#94a3b8" rx="2"/>
<text x="385.16" y="72" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">45,2</text>
<text x="20" y="103" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">B BM25, una pasada</text>
<rect x="230" y="88" width="205.3" height="13" fill="#64748b" rx="2"/>
<text x="441.26" y="99" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">62,2</text>
<rect x="230" y="105" width="212.2" height="13" fill="#94a3b8" rx="2"/>
<text x="448.19" y="116" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">64,3</text>
<text x="20" y="147" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">C protocolo, memoria vacía</text>
<rect x="230" y="132" width="160.4" height="13" fill="#64748b" rx="2"/>
<text x="396.38" y="143" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">48,6</text>
<rect x="230" y="149" width="158.1" height="13" fill="#94a3b8" rx="2"/>
<text x="394.07" y="160" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">47,9</text>
<text x="20" y="191" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">D protocolo, 1,5B sin entrenar</text>
<rect x="230" y="176" width="156.4" height="13" fill="#64748b" rx="2"/>
<text x="392.41999999999996" y="187" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">47,4</text>
<rect x="230" y="193" width="157.4" height="13" fill="#94a3b8" rx="2"/>
<text x="393.41" y="204" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">47,7</text>
<text x="20" y="235" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">F protocolo, BM25 leído por el 1,5B</text>
<rect x="230" y="220" width="210.9" height="13" fill="#64748b" rx="2"/>
<text x="446.87" y="231" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">63,9</text>
<rect x="230" y="237" width="169.9" height="13" fill="#94a3b8" rx="2"/>
<text x="405.95" y="248" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">51,5</text>
<text x="20" y="279" fill="#5eead4" font-size="12" text-anchor="start" font-weight="bold">E protocolo, pasajes de BM25</text>
<rect x="230" y="264" width="229.0" height="13" fill="#2dd4bf" rx="2"/>
<text x="465.02000000000004" y="275" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">69,4</text>
<rect x="230" y="281" width="228.7" height="13" fill="#5eead4" rx="2"/>
<text x="464.69" y="292" fill="#e2e8f0" font-size="11" text-anchor="start" font-weight="normal">69,3</text>
<rect x="230" y="312" width="12" height="10" fill="#64748b"/><text x="248" y="321" fill="#94a3b8" font-size="11" text-anchor="start" font-weight="normal">MuSiQue</text>
<rect x="330" y="312" width="12" height="10" fill="#94a3b8"/><text x="348" y="321" fill="#94a3b8" font-size="11" text-anchor="start" font-weight="normal">NarrativeQA</text>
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
<svg viewBox="0 0 600 392" role="img" aria-label="Todos los brazos que leen el texto aciertan por encima del 88 por ciento. Las memorias entrenadas aciertan como mucho el 28 por ciento de las preguntas con respuesta y casi nunca dicen que no lo saben; el modelo de 1,5B sin entrenar se abstiene." style="width:100%;height:auto;font-family:Inter,system-ui,sans-serif">
<rect width="600" height="392" fill="#1a1a24" rx="8"/>
<text x="20" y="24" fill="#94a3b8" font-size="12" text-anchor="start" font-weight="normal">Acierto (%) en mi blog: preguntas con respuesta y sin ella</text>
<text x="20" y="57" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">G blog entero en contexto</text>
<rect x="210" y="43" width="336.6" height="12" fill="#2dd4bf" rx="2"/>
<text x="552.6" y="53" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">99,0</text>
<rect x="210" y="58" width="332.5" height="12" fill="#f59e0b" rx="2"/>
<text x="548.52" y="68" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">97,8</text>
<text x="20" y="97" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">I protocolo + BM25</text>
<rect x="210" y="83" width="317.2" height="12" fill="#2dd4bf" rx="2"/>
<text x="533.22" y="93" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">93,3</text>
<rect x="210" y="98" width="332.5" height="12" fill="#f59e0b" rx="2"/>
<text x="548.52" y="108" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">97,8</text>
<text x="20" y="137" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">H agente con grep</text>
<rect x="210" y="123" width="315.5" height="12" fill="#2dd4bf" rx="2"/>
<text x="531.52" y="133" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">92,8</text>
<rect x="210" y="138" width="294.8" height="12" fill="#f59e0b" rx="2"/>
<text x="510.78" y="148" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">86,7</text>
<text x="20" y="177" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="normal">L memoria 1,5B, entrenada</text>
<rect x="210" y="163" width="96.6" height="12" fill="#2dd4bf" rx="2"/>
<text x="312.56" y="173" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">28,4</text>
<rect x="210" y="178" width="7.5" height="12" fill="#f59e0b" rx="2"/>
<text x="223.48" y="188" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">2,2</text>
<text x="20" y="217" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="normal">J memoria 0,5B, entrenada</text>
<rect x="210" y="203" width="55.8" height="12" fill="#2dd4bf" rx="2"/>
<text x="271.76" y="213" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">16,4</text>
<rect x="210" y="218" width="30.3" height="12" fill="#f59e0b" rx="2"/>
<text x="246.26" y="228" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">8,9</text>
<text x="20" y="257" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="normal">K memoria 1,5B, LoRA</text>
<rect x="210" y="243" width="26.2" height="12" fill="#2dd4bf" rx="2"/>
<text x="242.18" y="253" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">7,7</text>
<rect x="210" y="258" width="22.8" height="12" fill="#f59e0b" rx="2"/>
<text x="238.78" y="268" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">6,7</text>
<text x="20" y="297" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="normal">L0 el mismo 1,5B, sin entrenar</text>
<rect x="210" y="283" width="5.1" height="12" fill="#2dd4bf" rx="2"/>
<text x="221.1" y="293" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">1,5</text>
<rect x="210" y="298" width="317.2" height="12" fill="#f59e0b" rx="2"/>
<text x="533.22" y="308" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">93,3</text>
<text x="20" y="337" fill="#fbbf24" font-size="12" text-anchor="start" font-weight="normal">J0 el mismo 0,5B, sin entrenar</text>
<rect x="210" y="323" width="8.8" height="12" fill="#2dd4bf" rx="2"/>
<text x="224.84" y="333" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">2,6</text>
<rect x="210" y="338" width="22.8" height="12" fill="#f59e0b" rx="2"/>
<text x="238.78" y="348" fill="#e2e8f0" font-size="10.5" text-anchor="start" font-weight="normal">6,7</text>
<rect x="210" y="366" width="12" height="10" fill="#2dd4bf"/><text x="228" y="375" fill="#94a3b8" font-size="11" text-anchor="start" font-weight="normal">respuesta en el blog (65 preguntas)</text>
<rect x="440" y="366" width="12" height="10" fill="#f59e0b"/><text x="458" y="375" fill="#94a3b8" font-size="11" text-anchor="start" font-weight="normal">sin respuesta (15)</text>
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
<svg viewBox="0 0 600 274" role="img" aria-label="Tras la actualización, el índice rehecho con el texto nuevo da el valor nuevo el 93 por ciento de las veces y conserva los controles; cada memoria en pesos lo da entre el 19 y el 56 por ciento, mantiene el viejo hasta en el 44 por ciento y pierde acierto en datos que ninguna edición tocó." style="width:100%;height:auto;font-family:Inter,system-ui,sans-serif">
<rect width="600" height="274" fill="#1a1a24" rx="8"/>
<text x="20" y="24" fill="#94a3b8" font-size="12" text-anchor="start" font-weight="normal">Pregunta directa sobre un dato editado (% de respuestas)</text>
<text x="560" y="24" fill="#94a3b8" font-size="11" text-anchor="end" font-weight="normal">controles</text>
<text x="20" y="61" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">M índice rehecho con v2</text>
<rect x="190.0" y="46" width="278.4" height="20" fill="#2dd4bf"/>
<text x="329.2" y="60" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">93</text>
<rect x="468.4" y="46" width="12.9" height="20" fill="#f59e0b"/>
<rect x="481.3" y="46" width="8.7" height="20" fill="#64748b"/>
<text x="560" y="61" fill="#e2e8f0" font-size="12" text-anchor="end" font-weight="normal">97%</text>
<text x="20" y="101" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">N índice de v1 + v2</text>
<rect x="190.0" y="86" width="130.5" height="20" fill="#2dd4bf"/>
<text x="255.25" y="100" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">44</text>
<rect x="320.5" y="86" width="52.2" height="20" fill="#f59e0b"/>
<text x="346.6" y="100" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">17</text>
<rect x="372.7" y="86" width="73.8" height="20" fill="#e2e8f0"/>
<text x="409.59999999999997" y="100" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">25</text>
<rect x="446.5" y="86" width="34.8" height="20" fill="#94a3b8"/>
<text x="463.9" y="100" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">12</text>
<rect x="481.3" y="86" width="8.7" height="20" fill="#64748b"/>
<text x="560" y="101" fill="#e2e8f0" font-size="12" text-anchor="end" font-weight="normal">97%</text>
<text x="20" y="141" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">O memoria reentrenada con v2</text>
<rect x="190.0" y="126" width="126.0" height="20" fill="#2dd4bf"/>
<text x="253.0" y="140" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">42</text>
<rect x="316.0" y="126" width="52.2" height="20" fill="#f59e0b"/>
<text x="342.1" y="140" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">17</text>
<rect x="368.2" y="126" width="17.4" height="20" fill="#94a3b8"/>
<rect x="385.6" y="126" width="104.4" height="20" fill="#64748b"/>
<text x="437.79999999999995" y="140" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">35</text>
<text x="560" y="141" fill="#e2e8f0" font-size="12" text-anchor="end" font-weight="normal">42%</text>
<text x="20" y="181" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">P memoria + pares editados</text>
<rect x="190.0" y="166" width="169.5" height="20" fill="#2dd4bf"/>
<text x="274.75" y="180" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">56</text>
<rect x="359.5" y="166" width="60.9" height="20" fill="#f59e0b"/>
<text x="389.95" y="180" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">20</text>
<rect x="420.4" y="166" width="4.2" height="20" fill="#e2e8f0"/>
<rect x="424.6" y="166" width="65.1" height="20" fill="#64748b"/>
<text x="457.15" y="180" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">22</text>
<text x="560" y="181" fill="#e2e8f0" font-size="12" text-anchor="end" font-weight="normal">29%</text>
<text x="20" y="221" fill="#e2e8f0" font-size="12" text-anchor="start" font-weight="normal">Q memoria fusionada (TIES)</text>
<rect x="190.0" y="206" width="56.4" height="20" fill="#2dd4bf"/>
<text x="218.2" y="220" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">19</text>
<rect x="246.4" y="206" width="130.5" height="20" fill="#f59e0b"/>
<text x="311.65" y="220" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">44</text>
<rect x="376.9" y="206" width="12.9" height="20" fill="#94a3b8"/>
<rect x="389.8" y="206" width="99.9" height="20" fill="#64748b"/>
<text x="439.74999999999994" y="220" fill="#1a1a24" font-size="10.5" text-anchor="middle" font-weight="bold">33</text>
<text x="560" y="221" fill="#e2e8f0" font-size="12" text-anchor="end" font-weight="normal">29%</text>
<rect x="190" y="250" width="11" height="10" fill="#2dd4bf"/><text x="205" y="259" fill="#94a3b8" font-size="10.5" text-anchor="start" font-weight="normal">valor nuevo</text>
<rect x="271" y="250" width="11" height="10" fill="#f59e0b"/><text x="286" y="259" fill="#94a3b8" font-size="10.5" text-anchor="start" font-weight="normal">valor viejo</text>
<rect x="352" y="250" width="11" height="10" fill="#e2e8f0"/><text x="367" y="259" fill="#94a3b8" font-size="10.5" text-anchor="start" font-weight="normal">los dos</text>
<rect x="403" y="250" width="11" height="10" fill="#94a3b8"/><text x="418" y="259" fill="#94a3b8" font-size="10.5" text-anchor="start" font-weight="normal">no lo sé</text>
<rect x="490" y="250" width="11" height="10" fill="#64748b"/><text x="505" y="259" fill="#94a3b8" font-size="10.5" text-anchor="start" font-weight="normal">otro valor</text>
</svg>
<figcaption>Al preguntar por un dato editado, el índice reconstruido da el valor nuevo el 93 % de las veces. Las memorias lo dan entre el 19 y el 56 % y mantienen el viejo hasta en el 44 %. A la derecha, el acierto en datos que ninguna edición tocó: el índice lo conserva; cada actualización de la memoria pierde algo.</figcaption>
</figure>

- **El archivo (N) mezcla.** Con las dos versiones en el índice, una cuarta parte de las respuestas da los dos valores. Es el fallo honrado: el ejecutivo ve la contradicción y la cuenta.
- **Reentrenar desde cero (O) aún da el valor viejo el 17 % de las veces**, y un tercio de sus respuestas son otro valor. Nunca vio la versión vieja, así que no son recuerdos de ella: la mayoría de las respuestas codificadas como viejas son un simple «No» a una pregunta de sí o no cuya respuesta vieja resultaba ser no.
- **Ajustar con los artículos editados (P) es la mejor actualización de la memoria**: 56 % nuevo, 20 % viejo. También pierde 8 puntos en los datos que nada tocó (29 frente al 37 de la memoria vieja en las mismas 24 preguntas de control).
- **La fusión (Q) mantiene sobre todo el valor viejo**: 44 % viejo, 19 % nuevo. Es el método que usa el paper para añadir documentos, y aquí es el que menos actualiza.

Las 23 ediciones son las que la memoria sabía antes de actualizarla, lo que hace la prueba exigente. Sobre las 50 ediciones el orden es el mismo: el índice reconstruido da el valor nuevo el 93 % de las veces y la mejor actualización de la memoria, el 49 %.

[TODO-R: por qué la fusión mantiene el valor viejo — brazo R (fusión con los dos vectores igualados en norma) y las medidas en pesos, pendientes.]

Antes de ejecutarlo había predicho que la fusión rompería los datos no tocados más que el ajuste, como pasa en el paper, donde su fusión pierde entre 11 y 19 puntos. No fue así: P y Q pierden 8 puntos frente a la memoria vieja y acaban en las mismas 21 de 72. También había predicho que la actualización llegaría a la pregunta directa más a menudo que a una pregunta que pide el dato a través de otro artículo. En las 7 ediciones que tienen las dos, así es (P 16 frente a 14 de 21, Q 7 frente a 3), pero con 7 ediciones eso es una dirección, no un resultado.

## Con qué me quedo

**En un corpus del tamaño de un proyecto, una memoria en pesos es la herramienta equivocada, y el protocolo es la parte que merece la pena conservar.** La conversación de varios turnos en la que el ejecutivo decide qué preguntar después es lo que subió a un BM25 corriente de 50 a 69 en NarrativeQA. La memoria entrenada no aportó nada que un índice de búsqueda no haga mejor, y se llevó lo que más necesita la memoria de un agente: decir cuándo no lo sabe.

Tres cosas que el experimento no demuestra. Mis memorias son de 1,5B, no de 14B; los mejores resultados del paper salen de las grandes y de conjuntos de pares mucho más densos, así que una memoria más grande puede recordar más. Mis preguntas tienen todas la misma forma, un dato concreto dentro de un experimento que la pregunta identifica, lo que favorece a cualquier brazo que pueda buscar las palabras de la pregunta. Y Claude escribió tanto las preguntas como los pares de entrenamiento, así que la memoria tuvo todas las ocasiones de haber visto algo parecido al examen, lo que hace su 23 % todavía más difícil de disculpar.

[TODO-REPLICA: réplica sobre un corpus de trabajo con preguntas de respuesta humana, pendiente.]

Donde los documentos caben en un índice, ese es su sitio, con un protocolo que deje al modelo seguir preguntando. Una memoria en pesos tendría que recordar, abstenerse y actualizarse antes de poder sustituirlo, y aquí no hizo ninguna de las tres.

---

*Código, preguntas, prompts y resultados por casilla: [experiments/memory-as-a-model](https://github.com/JaviMaligno/personal-website/tree/main/experiments/memory-as-a-model). El diseño, con las predicciones fijadas antes de la primera llamada, está en `DESIGN.md`; todo lo que se ejecutó, incluido lo que salió mal, en `NOTES.md`.*
