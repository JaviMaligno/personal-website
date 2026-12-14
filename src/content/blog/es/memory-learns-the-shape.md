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

El paper es [MeMo: Memory as a Model](https://arxiv.org/abs/2605.15156) (Quek et al., 2026). Un modelo grande, el **ejecutivo**, no ve nunca los documentos. Le hace a un modelo pequeño ajustado, la **memoria**, hasta 16 subpreguntas en tres etapas (anclar el tema, identificar la entidad, encontrar la respuesta) y compone la respuesta con lo que le contesta. La memoria aprende los documentos a partir de pares pregunta-respuesta sintéticos que un modelo generador destila de ellos. En tres benchmarks gana a los baselines de recuperación.

Ya he escrito sobre [memorias que caducaron solas](/es/blog/the-memory-that-was-true) y sobre [si un agente debe compactar su historial o buscar en él](/es/blog/compact-or-look-it-up). Una memoria en pesos es el extremo de esa línea, así que la rehíce sobre mi propio blog y le hice las preguntas que importan para un agente.

**En resumen: sustituir un índice de búsqueda por una memoria entrenada es mala idea.** En mi blog la memoria recordó un dato de cada cuatro donde un índice acertaba nueve de cada diez; se inventó una respuesta cada vez que la respuesta no estaba; y cuando un dato cambió, el índice tardó dos segundos en actualizarse y la memoria horas de GPU, y aun así siguió contestando con el valor viejo. Lo que aporta el paper que merece la pena quedarse es el protocolo, no la memoria.

## El brazo que el paper deja fuera

**En el paper, la recuperación responde en una pasada y MeMo tiene 16 turnos.** Ningún brazo le da a la recuperación el mismo protocolo de varios turnos, así que el paper no puede decir cuánto de la ventaja es la memoria y cuánto la conversación. Su propia ablación apunta la respuesta: en una sola pasada, MeMo pierde contra los buscadores por 18 a 24 puntos en BrowseComp-Plus.

**Así que ejecuté el protocolo con un índice de palabras clave (BM25) como memoria, y ganó a todos los demás brazos que ejecuté.** El mismo ejecutivo que el paper (Gemini-3-Flash) y dos benchmarks públicos: MuSiQue, preguntas de varios saltos sobre párrafos de Wikipedia, y NarrativeQA, preguntas sobre libros enteros. Tres corridas de 300 y 293 preguntas, juzgadas por Gemini-3.1-Flash-Lite, un modelo más pequeño de la misma familia.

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
<rect x="20" y="454" width="326.2" height="17" fill="#64748b" rx="2"/>
<text x="354.18000000000006" y="469" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">69,4</text>
<rect x="20" y="475" width="325.7" height="17" fill="#94a3b8" rx="2"/>
<text x="353.71" y="490" fill="#e2e8f0" font-size="16" text-anchor="start" font-weight="normal">69,3</text>
<rect x="20" y="508" width="14" height="14" fill="#64748b"/><text x="40" y="521" fill="#94a3b8" font-size="16" text-anchor="start" font-weight="normal">MuSiQue</text>
<rect x="127" y="508" width="14" height="14" fill="#94a3b8"/><text x="147" y="521" fill="#94a3b8" font-size="16" text-anchor="start" font-weight="normal">NarrativeQA</text>
</svg>
<figcaption>El protocolo sobre pasajes de BM25 (E) es el mejor brazo en los dos benchmarks. Con una memoria vacía que siempre dice «no lo sé» (C), o con un 1,5B sin entrenar (D), el protocolo saca más o menos lo que el ejecutivo sabe solo (A).</figcaption>
</figure>

- **El protocolo sobre BM25 (E) gana:** 69,4 en MuSiQue y 69,3 en NarrativeQA, 20 puntos por encima de una sola pasada sobre los mismos pasajes en NarrativeQA.
- **El protocolo sin nada detrás no aporta nada.** Con una memoria que siempre contesta «no lo sé», o con un 1,5B sin entrenar, la nota se queda en lo que el ejecutivo sabe solo.

Mi arnés puntúa los baselines del paper muy por encima de sus cifras publicadas, así que estos resultados comparan mis brazos entre sí, no con las cifras del paper.

## Una memoria de mi propio blog

**En mi blog, todos los brazos que leen el texto aciertan por encima del 90 %; la mejor memoria entrenada, el 23 %.** El corpus son los 102 artículos en inglés de esta web, 265.000 palabras. Escribí 80 preguntas, cada una con la cita que la responde: 30 sobre un artículo, 20 que necesitan varios, 15 sobre un dato que un artículo posterior corrigió y 15 cuya respuesta no está en el blog.

Las memorias siguen la receta del paper al tamaño de un proyecto. Claude generó 15.320 pares pregunta-respuesta a partir de los artículos, y ajusté Qwen2.5 con ellos en las GPU gratuitas de Kaggle: un modelo de 0,5B (J), uno de 1,5B (L) y el de 1,5B con un adaptador LoRA (K). Entrenar L llevó 5 h 40 min. Frente a ellas, tres brazos que leen el texto: el blog entero en el contexto del ejecutivo (G), un agente con grep (H, lo que hace hoy mi propio agente de escritura del blog) y el protocolo sobre BM25 (I).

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

**La memoria aprende la forma de la respuesta, no el valor.** Para 51 de las 65 preguntas con respuesta, algún par de entrenamiento lleva la respuesta exacta; incluso en esas, L acierta una vez de cada tres. Un fallo típico: un artículo cuenta que un error costó 53 días de notificaciones push rotas. L se entrenó exactamente con ese par. Preguntada tres veces, contestó 43, 49 y 19 días: se quedó con que la respuesta es un número de días y perdió el número.

## Cuando la respuesta no está

**Las memorias entrenadas inventan una respuesta a casi cualquier pregunta sobre algo que el blog no dice, y el ejecutivo se la cree.** En las 15 preguntas sin respuesta, las memorias entrenadas dijeron «no está en el corpus» a menos del 1 % de las subpreguntas, y en 41 a 44 de las 45 casillas de cada memoria la respuesta final se construyó con lo que inventaron.

El modelo sin entrenar enseña de dónde viene. Antes de entrenar, Qwen 1,5B dice que no lo sabe casi siempre, así que el ejecutivo acaba absteniéndose: acierta el 93 % de las preguntas sin respuesta. El entrenamiento lo cambia por otra cosa: añade 52 respuestas correctas en las preguntas que la tienen y pierde 41 abstenciones correctas en las que no. Entrenada solo con preguntas que tienen respuesta, la memoria aprende que toda pregunta la tiene. No es una rareza de los modelos pequeños: cualquier modelo entrenado para contestar siempre aprende a contestarlo todo, y las formas de evitarlo (enseñarle a abstenerse, contrastar sus respuestas con los documentos) piden al menos tanta ingeniería como montar el índice de búsqueda desde el principio.

## Cuando un dato deja de ser cierto

**Reconstruir el índice actualiza el dato; ninguna de las formas de actualizar la memoria lo hace de forma fiable.** Cambié 50 datos del blog (una cifra, un nombre de modelo, una conclusión), lo que da una segunda versión del corpus, y probé cinco formas de pasar a ella. El análisis principal usa las 23 ediciones cuyo valor viejo la memoria sabía antes de actualizarla, para que «da el valor viejo» signifique que la actualización falló.

| Brazo | Cómo pasa a la versión nueva |
|---|---|
| M | Índice BM25 reconstruido con el texto nuevo |
| N | Índice que añade el texto nuevo y conserva el viejo (un archivo) |
| O | Memoria reentrenada desde cero con el texto nuevo |
| P | Memoria vieja ajustada con los pares de los artículos editados |
| Q | Memoria vieja fusionada con una memoria de los artículos editados (TIES, el método del paper) |

Un juez codificó cada respuesta como valor nuevo, viejo, los dos, «no lo sé» u otro valor, viendo los dos valores como A y B en orden aleatorio. Revisé a mano 24 de sus códigos; los 24 estaban bien.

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

- **El archivo (N) mezcla:** una cuarta parte de sus respuestas da los dos valores. El ejecutivo ve la contradicción y la cuenta.
- **Ajustar con los artículos editados (P) es la mejor actualización de la memoria**, y aun así da el valor nuevo solo el 56 % de las veces y pierde 8 puntos en los datos que nada tocó.
- **Reentrenar desde cero (O) no lo hace mejor:** 42 % de valor nuevo, y un tercio de sus respuestas son otro valor.
- **La fusión (Q), el método del paper para añadir documentos, mantiene sobre todo el valor viejo:** 44 % viejo, 19 % nuevo. El cambio de la memoria vieja respecto al modelo base es 1,38 veces mayor que el de la nueva, y donde los dos discrepan la fusión se pone del lado de la vieja el 83 % de las veces. Escalar los dos al mismo tamaño mueve la balanza (30 % nuevo) y les cuesta más a los datos no tocados (19 % de acierto).

Sobre las 50 ediciones el panorama es el mismo: el índice reconstruido da el valor nuevo el 93 % de las veces y la mejor actualización de la memoria, el 49 %.

## Lo que cuesta un dato nuevo

**Actualizar el índice lleva segundos; actualizar la memoria, horas, cada vez.** Reconstruir el índice BM25 del blog entero tardó 2,3 segundos en mi portátil. Actualizar la memoria supuso generar pares nuevos para los artículos editados (367 llamadas a Claude, unos 40 minutos) y después 2 h 15 min de GPU para la actualización más barata, o 4 h 25 min para reentrenar desde cero. Y tras todo eso dio el valor nuevo más o menos la mitad de las veces.

Casi toda la memoria que necesita un agente es de la que cambia: decisiones, estados, lo que era cierto la semana pasada. Una documentación que cambia cada día necesitaría una ronda nueva de generación y entrenamiento cada día, y la memoria iría siempre por detrás. Ese coste, más que ninguna nota, es lo que la descarta donde un índice funciona.

## Con qué me quedo

**Donde los documentos caben en un índice de búsqueda, usa el índice, no un modelo de memoria.** En mi blog la memoria entrenada perdió en las tres cosas que tiene que hacer la memoria de un agente:

- **Recordar:** un dato de cada cuatro, frente a nueve de cada diez de los brazos que leen el texto.
- **Decir «no lo sé»:** inventó una respuesta a casi todas las preguntas que no la tenían.
- **Actualizarse:** segundos para el índice frente a horas para la memoria, y aun así la mitad de las veces el valor viejo u otro.

Lo que sí se queda del paper es el protocolo: dejar que el modelo haga varias preguntas dirigidas en vez de recuperar una vez. Sobre un índice corriente fue el mejor brazo que ejecuté.

Tres límites. Mis memorias son de 1,5B, el tamaño que cualquiera puede entrenar en una GPU gratuita, no de los 14B del paper, y se entrenaron con muchos menos pares, así que una memoria más grande puede recordar más. Pero el paper declara entre 150 y 240 horas de GPU para generar los pares de un corpus y otras 90 a 180 en H200 para entrenar la memoria de 14B, y un cambio en los documentos supone volver a entrenar. Mis preguntas tienen todas la misma forma, un dato concreto que la pregunta identifica, lo que ayuda a cualquier brazo que busque las palabras de la pregunta. Y Claude escribió tanto las preguntas como los pares de entrenamiento, así que la memoria tuvo todas las ocasiones de haber visto algo parecido al examen, lo que hace su 23 % todavía más difícil de disculpar.

Después repetí los experimentos sobre un segundo corpus: 106 documentos de trabajo de un proyecto de software en el que participé (especificaciones, informes de QA, runbooks, feedback del cliente), con 80 preguntas, 63 de las cuales tienen por respuesta una decisión humana registrada en los documentos: un arreglo, una respuesta enviada al cliente, un resultado de QA. Misma receta, misma memoria de 1,5B. Volvió a recordar uno de cada cuatro datos (22 %, frente a entre el 82 y el 94 % de los brazos que leen el texto). En las actualizaciones, los documentos reales también le ponen las cosas más difíciles al índice: el dato viejo sigue escrito en los documentos anteriores al arreglo, y el índice reconstruido aún lo dio en 9 de 45 respuestas. Pero dio el valor nuevo en 30, frente a entre 6 y 12 de las memorias, que mantuvieron el viejo en entre 19 y 27.

---

*Código, preguntas, prompts y resultados por casilla: [experiments/memory-as-a-model](https://github.com/JaviMaligno/personal-website/tree/main/experiments/memory-as-a-model). El diseño, con las predicciones fijadas antes de la primera llamada, está en `DESIGN.md`; todo lo que se ejecutó, incluido lo que salió mal, en `NOTES.md`.*
