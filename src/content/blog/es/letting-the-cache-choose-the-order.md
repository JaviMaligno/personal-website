---
title: "Dejar que la caché elija el orden"
description: "Los ejemplos de few-shot y los documentos recuperados no suelen tener un orden propio, así que se pueden poner en el orden que siga a lo que ya está en caché. Medí lo que cuesta en un modelo abierto: donde el orden no significaba nada y los conjuntos se solapaban, tres veces más prefijo en caché sin pérdida medible en la calidad media; donde el orden llevaba relevancia, 7,2 puntos de F1."
pubDate: 2026-12-29
tags: ["IA", "LLM", "Prompt Caching", "RAG", "Investigación"]
lang: es
translationKey: letting-the-cache-choose-the-order
heroImage: "/blog/letting-the-cache-choose-the-order.png"
repoUrl: https://github.com/JaviMaligno/kv-cache-beyond-prefix
linkedinImage: /blog/letting-the-cache-choose-the-order-fig-2.png
---

<style>
.cco-fig { margin: 2rem 0; }
.cco-fig svg { width: 100%; height: auto; background: #1a1a24; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; }
.cco-fig figcaption { margin-top: 0.6rem; font-size: 0.9rem; color: #94a3b8; line-height: 1.5; }
.cco-short { margin: 1.5rem 0 2rem; padding: 1rem 1.25rem; border: 1px solid rgba(45,212,191,0.35); border-radius: 8px; background: rgba(45,212,191,0.06); }
.cco-short p { margin: 0 0 0.5rem; }
.cco-short ul { margin: 0; }
.cco-a { animation: cco-a 8s ease-in-out infinite; }
.cco-b { animation: cco-a 8s ease-in-out infinite; }
.cco-c { animation: cco-c 8s ease-in-out infinite; }
.cco-e { animation: cco-e 8s ease-in-out infinite; }
.cco-s1 { animation: cco-out 8s ease-in-out infinite; }
.cco-s2 { opacity: 0; animation: cco-in 8s ease-in-out infinite; }
@keyframes cco-a { 0%, 25% { transform: translateX(0); } 42%, 88% { transform: translateX(-144px); } 100% { transform: translateX(0); } }
@keyframes cco-c { 0%, 25% { transform: translateX(0); } 42%, 88% { transform: translateX(72px); } 100% { transform: translateX(0); } }
@keyframes cco-e { 0%, 25% { transform: translateX(0); } 42%, 88% { transform: translateX(216px); } 100% { transform: translateX(0); } }
@keyframes cco-out { 0%, 30% { opacity: 1; } 42%, 88% { opacity: 0; } 96%, 100% { opacity: 1; } }
@keyframes cco-in { 0%, 30% { opacity: 0; } 42%, 88% { opacity: 1; } 96%, 100% { opacity: 0; } }
@media (prefers-reduced-motion: reduce) { .cco-a, .cco-b, .cco-c, .cco-e, .cco-s1, .cco-s2 { animation: none; } }
</style>

En [Por qué el prompt caching solo guarda el principio](/es/blog/why-only-the-prefix-is-cached) expliqué por qué todas las APIs de LLM reutilizan solo un principio idéntico de tu prompt: lo que se guarda en caché son las notas que el modelo tomó mientras leía, y cada nota depende de todo lo que leyó antes. Cambia un bloque cerca del principio y todo lo que va detrás se vuelve a leer y a cobrar.

Esa regla tiene una consecuencia incómoda para los bloques que no tienen un orden propio. Un prompt [few-shot](https://en.wikipedia.org/wiki/Few-shot_learning) que elige ocho ejemplos resueltos para cada pregunta, o un prompt de [RAG](https://es.wikipedia.org/wiki/Generaci%C3%B3n_aumentada_por_recuperaci%C3%B3n) que pega los diez pasajes que devolvió una búsqueda, envía muchos de los mismos bloques una y otra vez, cada vez en un orden distinto. Para la caché, otro orden es otro prompt. El arreglo obvio es poner los bloques en el orden que siga a lo que ya está en caché. **El arreglo no es nuevo. Lo que quería saber es cuánto cuesta en respuestas, así que lo medí.**

<div class="cco-short">
<p><strong>La versión corta</strong></p>
<ul>
<li><strong>Los bloques sin orden propio pueden seguir a la caché.</strong> Reordenar ejemplos de few-shot, documentos recuperados o definiciones de herramientas para que coincidan con un principio ya cacheado es trabajo publicado, no mío.</li>
<li><strong>Donde el orden no significaba nada y los conjuntos se solapaban, salió casi gratis.</strong> En un modelo abierto de 3B, la parte de esos tokens servida desde la caché pasó del 12,8 % al 42,9 % (few-shot) y del 6,2 % al 22,6 % (preguntas sobre noticias), y la calidad media se quedó dentro del margen de 2 puntos que fijé de antemano. Aun así, respuestas concretas cambiaron, en las dos direcciones.</li>
<li><strong>Donde el orden llevaba relevancia, costó 7,2 puntos de F1</strong>, a cambio de nada, porque nada se repetía.</li>
<li><strong>Antes de reordenar, comprueba dos cosas:</strong> si tu orden actual vale algo y si tus peticiones comparten suficientes bloques como para pasar de un 22 % de aciertos.</li>
</ul>
</div>

## Por qué el orden decide lo que pagas

**La caché reutiliza un prompt solo hasta el primer bloque que difiere, así que los mismos bloques en otro orden se reutilizan solo hasta el primero que está fuera de sitio.** Este es el mecanismo con dos peticiones. La primera ya está en caché. La segunda comparte tres de sus cuatro ejemplos, pero la aplicación los pone en su propio orden, así que solo coinciden las instrucciones. Pon esos mismos cuatro bloques en el orden del camino cacheado y tres de ellos salen de la caché.

<figure class="cco-fig">
<svg viewBox="0 0 600 270" role="img" aria-label="Dos peticiones comparten tres de cuatro ejemplos. En el orden de la aplicación solo las instrucciones salen de la caché; reordenadas para seguir a la petición cacheada, salen las instrucciones y tres ejemplos." font-family="Inter,system-ui,sans-serif">
<text x="10" y="40" fill="#e2e8f0" font-size="12" font-weight="600">Petición 1</text>
<text x="10" y="56" fill="#94a3b8" font-size="10.5">ya en caché</text>
<g font-size="12" text-anchor="middle">
<rect x="150" y="30" width="64" height="34" rx="5" fill="rgba(45,212,191,0.16)" stroke="#2dd4bf"/><text x="182" y="51" fill="#e2e8f0">instr.</text>
<rect x="222" y="30" width="64" height="34" rx="5" fill="rgba(45,212,191,0.16)" stroke="#2dd4bf"/><text x="254" y="51" fill="#e2e8f0">A</text>
<rect x="294" y="30" width="64" height="34" rx="5" fill="rgba(45,212,191,0.16)" stroke="#2dd4bf"/><text x="326" y="51" fill="#e2e8f0">B</text>
<rect x="366" y="30" width="64" height="34" rx="5" fill="rgba(45,212,191,0.16)" stroke="#2dd4bf"/><text x="398" y="51" fill="#e2e8f0">C</text>
<rect x="438" y="30" width="64" height="34" rx="5" fill="rgba(45,212,191,0.16)" stroke="#2dd4bf"/><text x="470" y="51" fill="#e2e8f0">D</text>
<rect x="510" y="30" width="64" height="34" rx="5" fill="rgba(45,212,191,0.16)" stroke="#2dd4bf"/><text x="542" y="51" fill="#e2e8f0">pregunta</text>
</g>
<text x="10" y="130" fill="#e2e8f0" font-size="12" font-weight="600">Petición 2</text>
<text x="10" y="146" fill="#94a3b8" font-size="10.5">A, B, C y una E nueva</text>
<g font-size="12" text-anchor="middle">
<rect x="150" y="120" width="64" height="34" rx="5" fill="#242433" stroke="#64748b"/><text x="182" y="141" fill="#e2e8f0">instr.</text>
<g class="cco-e"><rect x="222" y="120" width="64" height="34" rx="5" fill="rgba(245,158,11,0.16)" stroke="#f59e0b"/><text x="254" y="141" fill="#fbbf24">E</text></g>
<g class="cco-c"><rect x="294" y="120" width="64" height="34" rx="5" fill="#242433" stroke="#64748b"/><text x="326" y="141" fill="#e2e8f0">C</text></g>
<g class="cco-a"><rect x="366" y="120" width="64" height="34" rx="5" fill="#242433" stroke="#64748b"/><text x="398" y="141" fill="#e2e8f0">A</text></g>
<g class="cco-b"><rect x="438" y="120" width="64" height="34" rx="5" fill="#242433" stroke="#64748b"/><text x="470" y="141" fill="#e2e8f0">B</text></g>
<rect x="510" y="120" width="64" height="34" rx="5" fill="#242433" stroke="#64748b"/><text x="542" y="141" fill="#e2e8f0">pregunta</text>
</g>
<g class="cco-s1">
<rect x="150" y="166" width="64" height="6" rx="3" fill="#2dd4bf"/>
<text x="150" y="196" fill="#5eead4" font-size="12" font-weight="600">Orden de la aplicación: solo las instrucciones salen de la caché.</text>
<text x="150" y="214" fill="#94a3b8" font-size="11">C va antes que A, así que la coincidencia se corta en el segundo bloque.</text>
</g>
<g class="cco-s2">
<rect x="150" y="166" width="280" height="6" rx="3" fill="#2dd4bf"/>
<text x="150" y="196" fill="#5eead4" font-size="12" font-weight="600">Orden de la caché: instrucciones, A, B y C salen de la caché.</text>
<text x="150" y="214" fill="#94a3b8" font-size="11">Solo E y la pregunta se calculan. Los mismos bloques.</text>
</g>
<text x="10" y="252" fill="#64748b" font-size="10">La barra verde azulada es la parte de la petición 2 servida desde la caché.</text>
</svg>
<figcaption>Los mismos cuatro bloques, dos órdenes. Seguir a la petición cacheada convierte un bloque reutilizado en cuatro sin cambiar qué ejemplos ve el modelo; lo único que puede cambiar es la respuesta, porque el modelo los lee en otro orden.</figcaption>
</figure>

**Que merezca la pena depende de cuántas veces acierte.** En [Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) y en los modelos actuales de [OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching), escribir un token en la caché cuesta 1,25 veces el precio normal de entrada (con duraciones de 5 y 30 minutos respectivamente), y volver a leerlo cuesta 0,1 veces en la mayoría de modelos. Si una parte $h$ de los tokens de una región sale de la caché y el resto se escribe, cachear esa región cuesta $0{,}1\,h + 1{,}25\,(1-h)$ veces lo que costaría no cachearla. Eso queda por debajo de 1 solo cuando

$$h > \frac{1{,}25 - 1}{1{,}25 - 0{,}1} \approx 21{,}7\,\%$$

**Conclusión de esta parte: cachear una región que acierta menos de un 22 % de las veces cuesta más que no cachearla.** Ese número vuelve al final.

## La idea está publicada; su precio no

**Tres artículos recientes reordenan los bloques del prompt para seguir a la caché.** [CacheWeaver](https://arxiv.org/abs/2606.19667) mantiene un árbol de prefijos con los órdenes de evidencias servidos hace poco y lo recorre de forma voraz para ordenar los documentos de la siguiente petición. [ContextPilot](https://arxiv.org/abs/2511.03475) reordena y quita duplicados de los bloques de contexto para maximizar la reutilización, y añade anotaciones breves para conservar la calidad de las respuestas. [KaleidoKV](https://arxiv.org/abs/2611.19253) recoloca las evidencias de un lote de preguntas de RAG offline para que más de ellas compartan prefijo. [RAGCache](https://arxiv.org/abs/2404.12457), que se suele citar junto a ellos, hace otra cosa: su caché mantiene los documentos en el orden del buscador, y lo que reordena es la cola de peticiones.

Lo que no encontré fue una medida del coste allí donde se sabe que el orden importa. Las comprobaciones de calidad publicadas son medias; ninguna cuenta cuántas respuestas concretas cambian, y ninguna prueba prompts de few-shot construidos como se suele hacer, con el ejemplo más parecido al final, junto a la pregunta. **Eso es lo que medí.**

## El experimento

**Cada prompt se calculó entero y de forma exacta; lo único que cambiaba entre versiones era el orden de los mismos bloques.** A diferencia de los experimentos del [artículo anterior](/es/blog/why-only-the-prefix-is-cached), aquí no se aproxima nada, así que cualquier cambio en la respuesta es efecto del orden y nada más. El modelo es [Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct), un modelo abierto pequeño, en media precisión y eligiendo siempre el token más probable, en dos de las GPU gratuitas de [Kaggle](https://www.kaggle.com/docs/notebooks).

Cinco escenarios, 4.650 preguntas en total:

| Escenario | Los bloques | El orden de la aplicación | Preguntas |
|---|---|---|---|
| [TREC](https://cogcomp.seas.upenn.edu/Data/QA/QC/) few-shot, 8 de 64 | 8 ejemplos resueltos de clasificar una pregunta en uno de seis tipos, elegidos de un banco de 64 por similitud de embeddings (unos 125 tokens en total) | El ejemplo más parecido, al final | 1.500 |
| TREC few-shot, 16 de 256 | 16 ejemplos de un banco de 256 (unos 250 tokens) | El ejemplo más parecido, al final | 1.500 |
| [MultiHopRAG](https://arxiv.org/abs/2401.15391) | 10 pasajes recuperados con [BM25](https://en.wikipedia.org/wiki/Okapi_BM25), la puntuación clásica de búsqueda por palabras clave, de entre 7.395 pasajes de noticias (unos 2.100 tokens) | La mejor puntuación BM25, primero | 850 |
| [HotpotQA](https://hotpotqa.github.io/) distractor | Los 10 párrafos de Wikipedia de cada pregunta: 2 que sostienen la respuesta y 8 de relleno (unos 1.400 tokens) | La mejor puntuación BM25 primero, dentro de los diez | 500 |
| [LongBench](https://github.com/THUDM/LongBench) | Contextos de 6.000 tokens de preguntas de varios saltos, sin ranking | El orden del dataset | 300 |

Para cada pregunta calculé la respuesta con hasta siete órdenes de los mismos bloques:

- **el orden de la aplicación** (arriba), la referencia;
- **el orden de la caché**, la prueba principal: el camino más largo de bloques ya cacheados, como lo elegiría una caché que sigue su propio contenido, y después el resto por popularidad;
- **un orden por hash del contenido**: los bloques ordenados por un hash de su texto, que no necesita recordar qué hay en caché;
- **un orden por popularidad**: primero los bloques que más se usan;
- **«anclado»**: el orden por popularidad con el bloque más relevante devuelto junto a la pregunta;
- **dos órdenes aleatorios**, para ver cuánto se mueven las respuestas cuando el orden cambia sin ningún motivo.

Para saber cuánto acertaría cada orden, pasé cada flujo de peticiones por una caché de prefijos simulada, en la que una entrada caduca 200 peticiones después de su último uso. **La tasa de aciertos es la parte de los tokens de ejemplos o pasajes que saldría de la caché**: un recuento de tokens, no un tiempo. Las preguntas que evalué son las últimas de cada flujo, así que la caché ya estaba caliente.

La medida de calidad es el acierto en TREC (la parte de las preguntas bien clasificadas) y el [F1](https://es.wikipedia.org/wiki/Valor-F) en los conjuntos de preguntas y respuestas (el solapamiento de palabras entre la respuesta y la correcta), las dos en puntos de 0 a 100. Antes de lanzar nada fijé la regla: **reordenar es aceptable si el intervalo [bootstrap](https://es.wikipedia.org/wiki/Bootstrapping_(estad%C3%ADstica)) pareado del 95 % del cambio de calidad se queda por encima de −2 puntos.**

## Donde el orden no significaba nada: el triple de reutilización, la misma calidad media

**Con ocho ejemplos, seguir a la caché subió la parte cacheada de los ejemplos del 12,8 % al 42,9 %, y el acierto no bajó: pasó del 70,1 % de preguntas bien al 72,3 %, un cambio de +2,2 puntos [+0,3, +4,0].** Eso cumple el margen. La subida en sí dice menos de la caché que de la referencia: el orden «el más parecido al final» de la aplicación no estaba ayudando, porque los dos órdenes aleatorios puntuaron más o menos igual.

**En MultiHopRAG, la parte cacheada de los pasajes pasó del 6,2 % al 22,6 %, y el F1 se movió +1,3 puntos [−0,5, +3,1] desde 56,1.** También cumple el margen.

**Con dieciséis ejemplos el resultado no es concluyente.** La parte cacheada pasó del 4,1 % al 20,0 % y el acierto se movió −0,6 puntos [−2,3, +1,2] desde el 79,4 %: el intervalo admite tanto una pérdida mayor que el margen como una pequeña ganancia.

**Misma calidad media no es lo mismo que mismas respuestas.** Con ocho ejemplos, el orden de la caché convirtió 117 respuestas incorrectas en correctas y 84 correctas en incorrectas, de 1.500. En MultiHopRAG, el F1 subió en 39 preguntas y bajó en 27, de 850. Ese movimiento es normal en este modelo: dos órdenes aleatorios ya discrepan en 218 de las 1.500 respuestas de TREC (14,5 %). Pero mis datos no demuestran que el orden de la caché cambie menos respuestas que uno aleatorio, así que no lo afirmo. Si tu aplicación necesita la misma respuesta cada vez que ve los mismos bloques, cualquier reordenación es un cambio que vas a notar.

<figure class="cco-fig">
<svg viewBox="0 0 600 400" role="img" aria-label="Por escenario, aciertos de caché comprados y cambio de calidad con intervalos del 95 por ciento: TREC con 8 ejemplos pasa del 12,8 al 42,9 por ciento de tokens en caché con +2,2 puntos de acierto; TREC con 16 ejemplos del 4,1 al 20,0 por ciento, −0,6 puntos, no concluyente; MultiHopRAG del 6,2 al 22,6 por ciento, +1,3 de F1; HotpotQA compra un 0,07 por ciento y pierde 7,2 de F1." font-family="Inter,system-ui,sans-serif">
<text x="270.0" y="26" text-anchor="middle" fill="#e2e8f0" font-size="11.5" font-weight="600">Tokens servidos de caché</text>
<text x="495.0" y="26" text-anchor="middle" fill="#e2e8f0" font-size="11.5" font-weight="600">Cambio de calidad frente a la app</text>
<line x1="178.0" y1="52" x2="178.0" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="178.0" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">0 %</text>
<line x1="214.8" y1="52" x2="214.8" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="214.8" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">10 %</text>
<line x1="251.6" y1="52" x2="251.6" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="251.6" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">20 %</text>
<line x1="288.4" y1="52" x2="288.4" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="288.4" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">30 %</text>
<line x1="325.2" y1="52" x2="325.2" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="325.2" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">40 %</text>
<line x1="362.0" y1="52" x2="362.0" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="362.0" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">50 %</text>
<line x1="402.0" y1="52" x2="402.0" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="402.0" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">−12,0</text>
<line x1="433.0" y1="52" x2="433.0" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="433.0" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">−9,0</text>
<line x1="464.0" y1="52" x2="464.0" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="464.0" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">−6,0</text>
<line x1="495.0" y1="52" x2="495.0" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="495.0" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">−3,0</text>
<line x1="526.0" y1="52" x2="526.0" y2="296" stroke="rgba(255,255,255,0.25)"/>
<text x="526.0" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">0</text>
<line x1="557.0" y1="52" x2="557.0" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="557.0" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">+3,0</text>
<line x1="588.0" y1="52" x2="588.0" y2="296" stroke="rgba(255,255,255,0.07)"/>
<text x="588.0" y="312" text-anchor="middle" fill="#94a3b8" font-size="10">+6,0</text>
<line x1="257.856" y1="52" x2="257.856" y2="296" stroke="#f59e0b" stroke-dasharray="4 4" stroke-width="1.3"/>
<text x="261.856" y="62" fill="#fbbf24" font-size="10">umbral 21,7 %</text>
<line x1="505.3333333333333" y1="52" x2="505.3333333333333" y2="296" stroke="#f59e0b" stroke-dasharray="4 4" stroke-width="1.3"/>
<text x="501.3333333333333" y="62" text-anchor="end" fill="#fbbf24" font-size="10">margen −2</text>
<text x="10" y="89" fill="#e2e8f0" font-size="12" font-weight="600">TREC few-shot</text>
<text x="10" y="104" fill="#94a3b8" font-size="10.5">8 de 64 ejemplos</text>
<line x1="225.104" y1="92" x2="335.87199999999996" y2="92" stroke="#64748b" stroke-width="2"/>
<circle cx="225.104" cy="92" r="5" fill="#1a1a24" stroke="#94a3b8" stroke-width="2"/>
<circle cx="335.87199999999996" cy="92" r="5.5" fill="#2dd4bf"/>
<text x="225.104" y="82" text-anchor="middle" fill="#94a3b8" font-size="10">12,8</text>
<rect x="320.7" y="71.5" width="30.4" height="14.5" fill="#1a1a24"/><text x="335.87199999999996" y="82" text-anchor="middle" fill="#5eead4" font-size="10.5" font-weight="600">42,9</text>
<line x1="529.1" y1="92" x2="567.3333333333334" y2="92" stroke="#2dd4bf" stroke-width="3" stroke-linecap="round"/>
<circle cx="548.7333333333333" cy="92" r="5.5" fill="#2dd4bf"/>
<rect x="509.2" y="71.5" width="79.1" height="14.5" fill="#1a1a24"/><text x="548.7333333333333" y="82" text-anchor="middle" fill="#2dd4bf" font-size="10.5" font-weight="600">+2,2 acierto</text>
<text x="10" y="147" fill="#e2e8f0" font-size="12" font-weight="600">TREC few-shot</text>
<text x="10" y="162" fill="#94a3b8" font-size="10.5">16 de 256 ejemplos</text>
<line x1="193.088" y1="150" x2="251.6" y2="150" stroke="#64748b" stroke-width="2"/>
<circle cx="193.088" cy="150" r="5" fill="#1a1a24" stroke="#94a3b8" stroke-width="2"/>
<circle cx="251.6" cy="150" r="5.5" fill="#2dd4bf"/>
<text x="193.088" y="140" text-anchor="middle" fill="#94a3b8" font-size="10">4,1</text>
<rect x="236.4" y="129.5" width="30.4" height="14.5" fill="#1a1a24"/><text x="251.6" y="140" text-anchor="middle" fill="#5eead4" font-size="10.5" font-weight="600">20,0</text>
<line x1="502.23333333333335" y1="150" x2="538.4" y2="150" stroke="#94a3b8" stroke-width="3" stroke-linecap="round"/>
<circle cx="519.8" cy="150" r="5.5" fill="#94a3b8"/>
<rect x="480.3" y="129.5" width="79.1" height="14.5" fill="#1a1a24"/><text x="519.8" y="140" text-anchor="middle" fill="#e2e8f0" font-size="10.5" font-weight="600">−0,6 acierto</text>
<text x="10" y="205" fill="#e2e8f0" font-size="12" font-weight="600">MultiHopRAG</text>
<text x="10" y="220" fill="#94a3b8" font-size="10.5">10 pasajes recuperados</text>
<line x1="200.816" y1="208" x2="261.168" y2="208" stroke="#64748b" stroke-width="2"/>
<circle cx="200.816" cy="208" r="5" fill="#1a1a24" stroke="#94a3b8" stroke-width="2"/>
<circle cx="261.168" cy="208" r="5.5" fill="#2dd4bf"/>
<text x="200.816" y="198" text-anchor="middle" fill="#94a3b8" font-size="10">6,2</text>
<rect x="246.0" y="187.5" width="30.4" height="14.5" fill="#1a1a24"/><text x="261.168" y="198" text-anchor="middle" fill="#5eead4" font-size="10.5" font-weight="600">22,6</text>
<line x1="520.8333333333334" y1="208" x2="558.0333333333333" y2="208" stroke="#2dd4bf" stroke-width="3" stroke-linecap="round"/>
<circle cx="539.4333333333334" cy="208" r="5.5" fill="#2dd4bf"/>
<rect x="515.1" y="187.5" width="48.6" height="14.5" fill="#1a1a24"/><text x="539.4333333333334" y="198" text-anchor="middle" fill="#2dd4bf" font-size="10.5" font-weight="600">+1,3 F1</text>
<text x="10" y="263" fill="#e2e8f0" font-size="12" font-weight="600">HotpotQA</text>
<text x="10" y="278" fill="#94a3b8" font-size="10.5">10 párrafos, orden BM25</text>
<line x1="178.0" y1="266" x2="178.2576" y2="266" stroke="#64748b" stroke-width="2"/>
<circle cx="178.0" cy="266" r="5" fill="#1a1a24" stroke="#94a3b8" stroke-width="2"/>
<circle cx="178.2576" cy="266" r="5.5" fill="#2dd4bf"/>
<text x="190.0" y="270" fill="#94a3b8" font-size="10">0 → 0,07</text>
<line x1="416.4666666666667" y1="266" x2="485.7" y2="266" stroke="#f59e0b" stroke-width="3" stroke-linecap="round"/>
<circle cx="451.6" cy="266" r="5.5" fill="#f59e0b"/>
<rect x="427.3" y="245.5" width="48.6" height="14.5" fill="#1a1a24"/><text x="451.6" y="256" text-anchor="middle" fill="#f59e0b" font-size="10.5" font-weight="600">−7,2 F1</text>
<circle cx="16" cy="352" r="5" fill="#1a1a24" stroke="#94a3b8" stroke-width="2"/><text x="26" y="356" fill="#94a3b8" font-size="10.5">orden de la aplicación</text>
<circle cx="166" cy="352" r="5.5" fill="#2dd4bf"/><text x="176" y="356" fill="#94a3b8" font-size="10.5">orden elegido por la caché</text>
<line x1="10" y1="372" x2="26" y2="372" stroke="#2dd4bf" stroke-width="3" stroke-linecap="round"/><text x="31" y="376" fill="#94a3b8" font-size="10.5">cumple el margen</text>
<line x1="134.6" y1="372" x2="150.6" y2="372" stroke="#94a3b8" stroke-width="3" stroke-linecap="round"/><text x="155.6" y="376" fill="#94a3b8" font-size="10.5">no concluyente</text>
<line x1="248.0" y1="372" x2="264.0" y2="372" stroke="#f59e0b" stroke-width="3" stroke-linecap="round"/><text x="269.0" y="376" fill="#94a3b8" font-size="10.5">pierde</text>
<text x="495.0" y="330" text-anchor="middle" fill="#64748b" font-size="9.5">puntos de acierto o de F1</text>
<text x="270.0" y="330" text-anchor="middle" fill="#64748b" font-size="9.5">HotpotQA: orden por hash del contenido (nada que reutilizar)</text>
</svg>
<figcaption>Donde los bloques no tienen un orden útil y los conjuntos se solapan (las tres primeras filas), el orden elegido por la caché compró tres veces más tokens en caché sin pérdida medible en la calidad media; donde el orden llevaba relevancia y nada se repite (HotpotQA), costó 7,2 puntos de F1 a cambio de casi nada. Las barras son intervalos pareados del 95 %; los aciertos son simulados, con entradas que caducan 200 peticiones después de su último uso.</figcaption>
</figure>

## Donde el orden llevaba relevancia: 7,2 puntos a cambio de nada

**En HotpotQA el orden de la aplicación hacía un trabajo real, y todos los órdenes que lo descartaron perdieron.** Ordenar los diez párrafos de cada pregunta por BM25 puso un párrafo de apoyo el primero en 448 de 500 prompts, frente a 97 de 500 en el orden del propio dataset, y los dos párrafos de apoyo en las dos primeras posiciones en 187 prompts, frente a 9. El orden por hash perdió 7,2 puntos de F1 [−10,6, −3,9] (desde 60,6) y 7,6 puntos de coincidencia exacta; el anclado perdió 5,6, y los dos aleatorios 4,5 y 6,7.

**Y no había nada que comprar.** Los párrafos de preguntas distintas de HotpotQA casi nunca se repiten, así que el orden por hash habría servido desde la caché un 0,07 % de sus tokens. Toda la pérdida, nada de ganancia.

La objeción obvia es que HotpotQA es injusto con la caché, porque ahí nada se repite. Para eso está: así es la recuperación abierta sobre un corpus grande, y en esa situación lo único que puede hacer la reordenación es afectar a las respuestas. En los contextos de LongBench, donde el orden no llevaba ningún ranking, el orden por hash movió el F1 −0,2 puntos [−4,4, +3,9]: demasiado pocas preguntas para decir nada en ningún sentido.

**Conclusión de esta parte: un orden por relevancia es información, y reordenar la tira.** Que eso cueste algo depende de lo bueno que fuera el ranking.

## Dos caminos intermedios y una costumbre que no aguantó

**Devolver el ejemplo más relevante junto a la pregunta redujo cuántas respuestas cambiaban, a costa de aciertos.** Con ocho ejemplos, el orden anclado cambió la respuesta, frente al orden de la aplicación, en el 10,8 % de las preguntas en lugar del 16,3 % de la popularidad sin más, y su parte cacheada bajó del 30,6 % al 26,3 %. Con dieciséis ejemplos, un 11,9 % en lugar de un 14,0 %, con un 10,7 % de aciertos en lugar de un 11,7 %. En MultiHopRAG no redujo los cambios (15,2 % frente a 14,0 %).

**Ordenar por un hash del contenido da parte de la ganancia sin ningún estado.** No necesita registro de lo que hay en caché, solo que todas las peticiones usen la misma ordenación. Llegó al 28,0 % de aciertos con ocho ejemplos (frente al 42,9 % siguiendo a la caché) y al 12,2 % en MultiHopRAG (frente al 22,6 %): entre un tercio y la mitad de la ganancia, según el escenario.

```python
import hashlib

# Bloques sin orden propio, ordenados igual en todas las peticiones
blocks.sort(key=lambda text: hashlib.sha1(text.encode()).hexdigest())
```

**«El ejemplo más parecido al final» no mostró una ventaja consistente.** Es una costumbre habitual en los prompts de few-shot. Frente a la media de los dos órdenes aleatorios puntuó −1,5 puntos [−3,1, +0,03] con ocho ejemplos y +1,1 [−0,4, +2,5] con dieciséis. En este modelo y esta tarea, no era el orden lo que importaba.

## Cuánto compra depende de tu tráfico

**Las tasas de aciertos de arriba son un escenario, y la misma reordenación compra cantidades muy distintas en otro.** En la simulación una entrada vive 200 peticiones después de su último uso. Sobre las mismas preguntas de MultiHopRAG, con entradas que caducan a las 20 peticiones el orden de la caché sube la parte cacheada del 1,8 % al 10,0 %; con entradas que no caducan nunca, del 30,7 % al 49,9 %. (Con cada una de esas duraciones la caché elegiría otros órdenes, así que los resultados de calidad de arriba valen solo para el escenario de 200 peticiones.)

<figure class="cco-fig">
<svg viewBox="0 0 600 230" role="img" aria-label="Aciertos de caché en MultiHopRAG con el orden de la aplicación y el elegido por la caché con tres duraciones: del 1,8 al 10,0 por ciento si las entradas caducan tras 20 peticiones, del 6,2 al 22,6 tras 200, del 30,7 al 49,9 si no caducan; el umbral de rentabilidad es el 21,7 por ciento." font-family="Inter,system-ui,sans-serif">
<text x="382.5" y="26" text-anchor="middle" fill="#e2e8f0" font-size="11.5" font-weight="600">MultiHopRAG: parte de los tokens de pasajes servida de caché</text>
<line x1="190.0" y1="44" x2="190.0" y2="185" stroke="rgba(255,255,255,0.07)"/>
<text x="190.0" y="201" text-anchor="middle" fill="#94a3b8" font-size="10">0 %</text>
<line x1="254.16666666666669" y1="44" x2="254.16666666666669" y2="185" stroke="rgba(255,255,255,0.07)"/>
<text x="254.16666666666669" y="201" text-anchor="middle" fill="#94a3b8" font-size="10">10 %</text>
<line x1="318.33333333333337" y1="44" x2="318.33333333333337" y2="185" stroke="rgba(255,255,255,0.07)"/>
<text x="318.33333333333337" y="201" text-anchor="middle" fill="#94a3b8" font-size="10">20 %</text>
<line x1="382.5" y1="44" x2="382.5" y2="185" stroke="rgba(255,255,255,0.07)"/>
<text x="382.5" y="201" text-anchor="middle" fill="#94a3b8" font-size="10">30 %</text>
<line x1="446.6666666666667" y1="44" x2="446.6666666666667" y2="185" stroke="rgba(255,255,255,0.07)"/>
<text x="446.6666666666667" y="201" text-anchor="middle" fill="#94a3b8" font-size="10">40 %</text>
<line x1="510.8333333333333" y1="44" x2="510.8333333333333" y2="185" stroke="rgba(255,255,255,0.07)"/>
<text x="510.8333333333333" y="201" text-anchor="middle" fill="#94a3b8" font-size="10">50 %</text>
<line x1="575.0" y1="44" x2="575.0" y2="185" stroke="rgba(255,255,255,0.07)"/>
<text x="575.0" y="201" text-anchor="middle" fill="#94a3b8" font-size="10">60 %</text>
<line x1="329.2416666666667" y1="44" x2="329.2416666666667" y2="185" stroke="#f59e0b" stroke-dasharray="4 4" stroke-width="1.3"/>
<text x="333.2416666666667" y="54" fill="#fbbf24" font-size="10">umbral 21,7 %</text>
<text x="10" y="84" fill="#e2e8f0" font-size="11.5">caducan tras 20 peticiones</text>
<line x1="201.3575" y1="80" x2="253.91" y2="80" stroke="#64748b" stroke-width="2"/>
<circle cx="201.3575" cy="80" r="5" fill="#1a1a24" stroke="#94a3b8" stroke-width="2"/>
<circle cx="253.91" cy="80" r="5.5" fill="#2dd4bf"/>
<text x="201.3575" y="70" text-anchor="middle" fill="#94a3b8" font-size="10">1,8</text>
<rect x="238.7" y="59.5" width="30.4" height="14.5" fill="#1a1a24"/><text x="253.91" y="70" text-anchor="middle" fill="#5eead4" font-size="10.5" font-weight="600">10,0</text>
<text x="10" y="129" fill="#e2e8f0" font-size="11.5">caducan tras 200 peticiones</text>
<line x1="229.78333333333333" y1="125" x2="334.82416666666666" y2="125" stroke="#64748b" stroke-width="2"/>
<circle cx="229.78333333333333" cy="125" r="5" fill="#1a1a24" stroke="#94a3b8" stroke-width="2"/>
<circle cx="334.82416666666666" cy="125" r="5.5" fill="#2dd4bf"/>
<text x="229.78333333333333" y="115" text-anchor="middle" fill="#94a3b8" font-size="10">6,2</text>
<rect x="319.6" y="104.5" width="30.4" height="14.5" fill="#1a1a24"/><text x="334.82416666666666" y="115" text-anchor="middle" fill="#5eead4" font-size="10.5" font-weight="600">22,6</text>
<text x="10" y="174" fill="#e2e8f0" font-size="11.5">no caducan</text>
<line x1="386.9275" y1="170" x2="510.4483333333333" y2="170" stroke="#64748b" stroke-width="2"/>
<circle cx="386.9275" cy="170" r="5" fill="#1a1a24" stroke="#94a3b8" stroke-width="2"/>
<circle cx="510.4483333333333" cy="170" r="5.5" fill="#2dd4bf"/>
<text x="386.9275" y="160" text-anchor="middle" fill="#94a3b8" font-size="10">30,7</text>
<rect x="495.3" y="149.5" width="30.4" height="14.5" fill="#1a1a24"/><text x="510.4483333333333" y="160" text-anchor="middle" fill="#5eead4" font-size="10.5" font-weight="600">49,9</text>
<circle cx="16" cy="218" r="5" fill="#1a1a24" stroke="#94a3b8" stroke-width="2"/><text x="26" y="222" fill="#94a3b8" font-size="10.5">orden de la aplicación</text>
<circle cx="186" cy="218" r="5.5" fill="#2dd4bf"/><text x="196" y="222" fill="#94a3b8" font-size="10.5">orden elegido por la caché</text>
</svg>
<figcaption>La misma reordenación sobre las mismas preguntas compra cantidades muy distintas según cuánto tráfico llega a la caché antes de que caduquen las entradas. Solo por encima de la línea discontinua cachear esta región cuesta menos que no cachearla, con la escritura a 1,25× y la lectura a 0,1× del precio de entrada.</figcaption>
</figure>

**Conclusión de esta parte: que reordenar compense depende menos de la política que de cuántas peticiones llegan a la caché mientras sus bloques siguen en ella.** En el escenario de 200 peticiones, el orden de la aplicación queda por debajo del umbral del 21,7 % en todos los escenarios; seguir a la caché sube los prompts de ocho ejemplos muy por encima (42,9 %) y deja MultiHopRAG justo en él (22,6 %).

## Qué haría con mis propios prompts

**Antes de reordenar nada, comprobaría dos cosas.**

1. **¿Vale algo mi orden actual?** Lanza las mismas preguntas con los bloques barajados y compara. Si la calidad baja, como con el ranking BM25 en HotpotQA, el orden lleva información: mantenlo, o al menos deja el bloque más relevante donde el modelo lo espera. Si no se mueve nada, el orden se puede regalar.
2. **¿Comparten bloques mis peticiones?** Registra qué bloques usa cada petición y pásalos por una caché de prefijos sencilla con la duración que te da tu proveedor. Si la tasa de aciertos se queda por debajo del 22 % y tu proveedor cobra las escrituras en caché, cachear esa región cuesta más de lo que ahorra, sea cual sea el orden.

Si las dos respuestas son favorables, ordenar los bloques por un hash de su contenido es el paso que no necesita infraestructura, y seguir a la caché es el paso que compra el resto. En cualquier caso, el cambio se nota en respuestas concretas antes que en la media.

## Límites

- Un modelo (Qwen2.5-3B-Instruct, media precisión, siempre el token más probable) y un único flujo de peticiones por escenario.
- Las tasas de aciertos son partes simuladas de los tokens de ejemplos o pasajes, con una sola duración de caché y contando solo bloques enteros: sin instrucciones compartidas, sin bloques parciales, sin tiempo de búsqueda. No se cronometró nada.
- Los ejemplos de TREC son cortos: toda la región de ejemplos ocupa unos 125 o 250 tokens, por debajo del mínimo cacheable de cualquier proveedor. Lo que se traslada es la proporción y el efecto en la calidad, no la factura de este prompt concreto.
- En HotpotQA, los órdenes por popularidad y de la caché de la ejecución eran por error copias del orden por hash, así que ahí solo el hash, el anclado y los aleatorios son comparaciones distintas. Órdenes de popularidad reales habrían acertado un 0,12 % de los tokens: no cambia nada de la lectura.
- Las cinco comparaciones principales no están corregidas por multiplicidad. Al 99 %, las dos que cumplen el margen siguen por encima de −2, pero el intervalo de ocho ejemplos pasa a incluir el cero.
- No probé definiciones de herramientas, que son el tercer tipo de bloque sin orden propio.

---

*Código, la simulación de la caché, los resultados en bruto y el análisis completo, con la tasa de aciertos y el cambio de calidad de cada orden: [github.com/JaviMaligno/kv-cache-beyond-prefix](https://github.com/JaviMaligno/kv-cache-beyond-prefix) ([resultados de este experimento](https://github.com/JaviMaligno/kv-cache-beyond-prefix/blob/new-methods/RESULTS.md#j--quality-cost-of-a-cache-chosen-order-2026-12-03-1503-min), en inglés). El contexto sobre qué guarda la caché y por qué solo se reutiliza el prefijo está en [Por qué el prompt caching solo guarda el principio](/es/blog/why-only-the-prefix-is-cached).*
