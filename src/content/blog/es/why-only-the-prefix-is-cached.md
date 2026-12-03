---
title: "Por qué el prompt caching solo guarda el principio"
description: "Todas las APIs de LLM cachean solo un prefijo idéntico, y parece arbitrario. No lo es. Reutilicé pasajes cacheados fuera de su sitio en un modelo abierto: arreglar la posición sale gratis y no cambia nada; lo que cuesta precisión es lo que cada token cacheado ya había leído, y cuánto depende de la tarea."
pubDate: 2026-12-29
tags: ["IA", "LLM", "Prompt Caching", "Inferencia", "Investigación"]
lang: es
translationKey: why-only-the-prefix-is-cached
heroImage: "/blog/why-only-the-prefix-is-cached.png"
repoUrl: https://github.com/JaviMaligno/kv-cache-beyond-prefix
linkedinImage: /blog/why-only-the-prefix-is-cached-fig-5.png
linkedinLinks:
  - label: "Where I measured the 41 % and the 5.2x"
    url: https://www.javieraguilar.ai/en/blog/when-the-fact-stops-being-true
---

<style>
.pfx-fig { margin: 2rem 0; }
.pfx-fig svg { width: 100%; height: auto; background: #1a1a24; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; }
.pfx-fig figcaption { margin-top: 0.6rem; font-size: 0.9rem; color: #94a3b8; line-height: 1.5; }
.pfx-short { margin: 1.5rem 0 2rem; padding: 1rem 1.25rem; border: 1px solid rgba(45,212,191,0.35); border-radius: 8px; background: rgba(45,212,191,0.06); }
.pfx-short p { margin: 0 0 0.5rem; }
.pfx-short ul { margin: 0; }
.pfx-rot-slow { transform-box: view-box; transform-origin: 120px 140px; animation: pfx-turn 6s ease-in-out infinite; }
.pfx-rot-fast { transform-box: view-box; transform-origin: 240px 110px; animation: pfx-turn-fast 6s ease-in-out infinite; }
.pfx-pos-a { animation: pfx-fade-out 6s ease-in-out infinite; }
.pfx-pos-b { opacity: 0; animation: pfx-fade-in 6s ease-in-out infinite; }
.pfx-attn path { stroke-dasharray: 260; stroke-dashoffset: 260; animation: pfx-draw 6s ease-in-out infinite; }
@keyframes pfx-turn { 0%, 15% { transform: rotate(0deg); } 55%, 85% { transform: rotate(-140deg); } 100% { transform: rotate(0deg); } }
@keyframes pfx-turn-fast { 0%, 15% { transform: rotate(0deg); } 55%, 85% { transform: rotate(-420deg); } 100% { transform: rotate(0deg); } }
@keyframes pfx-fade-out { 0%, 30% { opacity: 1; } 45%, 88% { opacity: 0; } 100% { opacity: 1; } }
@keyframes pfx-fade-in { 0%, 30% { opacity: 0; } 45%, 88% { opacity: 1; } 100% { opacity: 0; } }
@keyframes pfx-draw { 0%, 10% { stroke-dashoffset: 260; } 50%, 90% { stroke-dashoffset: 0; } 100% { stroke-dashoffset: 260; } }
@media (prefers-reduced-motion: reduce) {
  .pfx-rot-slow, .pfx-rot-fast, .pfx-pos-a, .pfx-pos-b { animation: none; }
  .pfx-attn path { animation: none; stroke-dashoffset: 0; }
}
</style>

Si llamas a modelos de lenguaje por API, el prompt caching es el mayor descuento de tu factura. Si vuelves a mandar el mismo prompt de sistema largo en pocos minutos, el proveedor te cobra una fracción: una décima parte en la mayoría de modelos de Claude y de OpenAI. En [Cuando el dato deja de ser cierto](/es/blog/when-the-fact-stops-being-true) hice tres veces y media más largas las instrucciones de un agente y su factura bajó un 41 %, porque las instrucciones largas superaban el tamaño mínimo para cachearse. El mismo contenido con un bloque que cambiaba en cada paso puesto delante costaba 5,2 veces más.

Ese segundo número es la regla con la que se topa todo el mundo: **solo se reutiliza un principio idéntico**. Cambia un token cerca del principio y todo lo que va detrás se vuelve a leer y a cobrar, aunque sea el mismo texto que mandaste hace un minuto. Parece arbitrario. Un documento recuperado es el mismo documento vaya primero o quinto, así que ¿por qué no se puede reutilizar su copia cacheada caiga donde caiga? Leí lo que dice la investigación y luego lo medí en un modelo abierto.

<div class="pfx-short">
<p><strong>La versión corta</strong></p>
<ul>
<li><strong>Todas las APIs cachean solo un prefijo idéntico</strong>, y cambiar un token invalida todo lo que va detrás.</li>
<li><strong>No es arbitrario.</strong> Mover un pasaje cacheado a otra posición se corrige de forma exacta. Lo que no se corrige es que cada token cacheado ya resume el texto que leyó antes que él, y un pasaje cacheado por su cuenta nunca leyó lo que ahora tiene delante.</li>
<li><strong>Eso cuesta precisión, en una medida que depende de la tarea.</strong> En mis pruebas: nada medible cuando el pasaje no necesita lo que va antes, entre una cuarta parte y dos quintos de la nota en preguntas que combinan pasajes, y la mayor parte en prompts few-shot.</li>
<li><strong>Para quien usa la API, la regla no cambia:</strong> lo que nunca cambia va primero; fechas, IDs y la pregunta, al final.</li>
</ul>
</div>

## Todas las APIs cachean el prefijo, y solo el prefijo

**Revisé la documentación actual de siete proveedores: todos reutilizan solo un prefijo idéntico.** Anthropic, OpenAI, Google Gemini, AWS Bedrock, DeepSeek, Mistral y xAI cambian en los detalles (el tamaño mínimo, cuánto vive una entrada, si escribir en la caché cuesta más), pero ninguno reutiliza nada que no esté al principio.

Cómo lo hacen explica mi 5,2×. El prompt se corta en bloques, y cada bloque se guarda con un hash de su propio contenido *más el hash del bloque anterior*. [vLLM](https://docs.vllm.ai/en/latest/design/prefix_caching.html), el motor de inferencia de código abierto, lo documenta así, y [Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) describe su hash como acumulativo. Cambia un token del bloque 2 y el bloque 2 tiene otro hash; el bloque 3 incluye ese hash, así que también falla, y lo mismo todo lo que viene después.

<figure class="pfx-fig">
<svg viewBox="0 0 600 220" role="img" aria-label="Un prompt cortado en cinco bloques, cada uno con un hash que incluye el del bloque anterior: cambiar un token del bloque 2 cambia el hash del bloque 2 y de todos los siguientes, así que solo el bloque 1 se lee de la caché." xmlns="http://www.w3.org/2000/svg" style="font-family:Inter,system-ui,sans-serif">
  <text x="20" y="30" fill="#e2e8f0" font-size="13" font-weight="600">Petición 1</text>
  <g font-size="12" text-anchor="middle">
    <rect x="20" y="42" width="100" height="40" rx="5" fill="#0f2a2a" stroke="#2dd4bf"/><text x="70" y="60" fill="#e2e8f0">instrucciones</text><text x="70" y="75" fill="#5eead4" font-family="ui-monospace,monospace" font-size="10">h1</text>
    <rect x="135" y="42" width="100" height="40" rx="5" fill="#0f2a2a" stroke="#2dd4bf"/><text x="185" y="60" fill="#e2e8f0">herramientas</text><text x="185" y="75" fill="#5eead4" font-family="ui-monospace,monospace" font-size="10">h2 = H(h1, …)</text>
    <rect x="250" y="42" width="100" height="40" rx="5" fill="#0f2a2a" stroke="#2dd4bf"/><text x="300" y="60" fill="#e2e8f0">documento</text><text x="300" y="75" fill="#5eead4" font-family="ui-monospace,monospace" font-size="10">h3 = H(h2, …)</text>
    <rect x="365" y="42" width="100" height="40" rx="5" fill="#0f2a2a" stroke="#2dd4bf"/><text x="415" y="60" fill="#e2e8f0">chat previo</text><text x="415" y="75" fill="#5eead4" font-family="ui-monospace,monospace" font-size="10">h4 = H(h3, …)</text>
    <rect x="480" y="42" width="100" height="40" rx="5" fill="#1f2937" stroke="#64748b"/><text x="530" y="66" fill="#94a3b8">pregunta</text>
  </g>
  <text x="20" y="124" fill="#e2e8f0" font-size="13" font-weight="600">Petición 2: cambia una fecha en el bloque de herramientas</text>
  <g font-size="12" text-anchor="middle">
    <rect x="20" y="136" width="100" height="40" rx="5" fill="#0f2a2a" stroke="#2dd4bf"/><text x="70" y="154" fill="#e2e8f0">instrucciones</text><text x="70" y="169" fill="#5eead4" font-family="ui-monospace,monospace" font-size="10">h1 ✓ acierto</text>
    <rect x="135" y="136" width="100" height="40" rx="5" fill="#2a1f0a" stroke="#f59e0b"/><text x="185" y="154" fill="#e2e8f0">herramientas*</text><text x="185" y="169" fill="#fbbf24" font-family="ui-monospace,monospace" font-size="10">h2' ✗</text>
    <rect x="250" y="136" width="100" height="40" rx="5" fill="#2a1f0a" stroke="#f59e0b" stroke-dasharray="4 3"/><text x="300" y="154" fill="#e2e8f0">documento</text><text x="300" y="169" fill="#fbbf24" font-family="ui-monospace,monospace" font-size="10">h3' ✗</text>
    <rect x="365" y="136" width="100" height="40" rx="5" fill="#2a1f0a" stroke="#f59e0b" stroke-dasharray="4 3"/><text x="415" y="154" fill="#e2e8f0">chat previo</text><text x="415" y="169" fill="#fbbf24" font-family="ui-monospace,monospace" font-size="10">h4' ✗</text>
    <rect x="480" y="136" width="100" height="40" rx="5" fill="#1f2937" stroke="#64748b"/><text x="530" y="160" fill="#94a3b8">pregunta</text>
  </g>
  <text x="300" y="205" fill="#94a3b8" font-size="11.5" text-anchor="middle">mismo texto, otro hash: todo lo que va tras el primer cambio se lee y se cobra otra vez</text>
</svg>
<figcaption>La clave de cada bloque incluye la del bloque anterior, así que un token cambiado invalida todos los bloques siguientes, por idéntico que sea su texto.</figcaption>
</figure>

**Conclusión de esta parte: la cadena de hashes es lo que hace que importe el orden.** Pero la cadena es una decisión de ingeniería, y las decisiones de ingeniería se pueden cambiar. La pregunta de verdad es si un bloque cacheado que ahora va detrás de *otro* texto seguiría siendo correcto, y para eso hay que mirar qué se guarda en realidad.

## Qué se cachea, y las dos cosas que se rompen al moverlo

**Lo que se cachea no es tu texto, sino las notas que el modelo tomó al leerlo.** Mientras lee un prompt, el modelo calcula para cada token, en cada capa, dos vectores: una *clave*, que los tokens posteriores usan para decidir si este token les interesa, y un *valor*, la información que toman de él si les interesa. Juntos son la [caché KV](https://huggingface.co/docs/transformers/en/kv_cache), y reutilizarlos es lo que ahorra el prompt caching. En esas notas entran dos cosas además del propio token.

**La primera es la posición del token, y se puede corregir de forma exacta.** La mayoría de modelos abiertos marcan la posición con [RoPE](https://arxiv.org/abs/2104.09864): cada clave se parte en pares de números, y cada par se gira como la aguja de un reloj un ángulo que crece con la posición del token, unos pares deprisa y otros despacio. Para llevar una clave cacheada de la posición 0 a la 1.000 basta con girar cada par lo que habrían añadido 1.000 posiciones. En el modelo que usé, codificar un pasaje directamente en la posición 4.000, o codificarlo en la 0 y girarlo, da las mismas claves salvo ruido de coma flotante.

**La segunda es lo que el token leyó, y eso no se corrige.** Las notas de un token se calculan [atendiendo](https://jalammar.github.io/illustrated-transformer/) a todos los tokens anteriores: «París» detrás de «La capital de Francia es» lleva algo de esa frase. Un pasaje cacheado por su cuenta nunca leyó el texto que ahora tiene delante, así que sus notas describen una lectura que en este prompt no ocurrió. Ningún giro añade eso; el único arreglo exacto es recalcular las notas, que es justo el trabajo que la caché quería ahorrar.

<figure class="pfx-fig">
<svg viewBox="0 0 600 300" role="img" aria-label="Animación. Izquierda: una clave dibujada como una flecha en un dial gira cuando el token pasa de la posición 0 a la 1.000, y un segundo dial más rápido gira también; mover una clave cacheada a otra posición es solo girarla más, y es exacto. Derecha: la palabra París leída tras «La capital de Francia es» tiene líneas de atención a las palabras anteriores, y la misma palabra cacheada sola no tiene ninguna; ningún giro añade lo que nunca leyó." xmlns="http://www.w3.org/2000/svg" style="font-family:Inter,system-ui,sans-serif">
  <text x="150" y="26" fill="#e2e8f0" font-size="14" font-weight="600" text-anchor="middle">Posición: un giro</text>
  <text x="150" y="44" fill="#94a3b8" font-size="11.5" text-anchor="middle">cada clave se gira un ángulo que marca su posición</text>
  <circle cx="120" cy="140" r="70" fill="none" stroke="#64748b" stroke-dasharray="3 4"/>
  <circle cx="120" cy="140" r="3" fill="#e2e8f0"/>
  <g class="pfx-rot-slow"><line x1="120" y1="140" x2="190" y2="140" stroke="#2dd4bf" stroke-width="4" stroke-linecap="round"/><polygon points="190,133 204,140 190,147" fill="#2dd4bf"/></g>
  <circle cx="240" cy="110" r="28" fill="none" stroke="#64748b" stroke-dasharray="3 4"/>
  <circle cx="240" cy="110" r="2" fill="#e2e8f0"/>
  <g class="pfx-rot-fast"><line x1="240" y1="110" x2="266" y2="110" stroke="#5eead4" stroke-width="3" stroke-linecap="round"/></g>
  <text x="240" y="156" fill="#94a3b8" font-size="10.5" text-anchor="middle">otro par de</text>
  <text x="240" y="169" fill="#94a3b8" font-size="10.5" text-anchor="middle">números, más rápido</text>
  <text class="pfx-pos-a" x="120" y="236" fill="#e2e8f0" font-size="13" text-anchor="middle" font-family="ui-monospace,monospace">posición 0</text>
  <text class="pfx-pos-b" x="120" y="236" fill="#fbbf24" font-size="13" text-anchor="middle" font-family="ui-monospace,monospace">posición 1.000</text>
  <text x="150" y="268" fill="#5eead4" font-size="12" text-anchor="middle">mover una clave cacheada = girarla más</text>
  <text x="150" y="285" fill="#5eead4" font-size="12" text-anchor="middle" font-weight="600">exacto y casi gratis</text>
  <line x1="300" y1="20" x2="300" y2="285" stroke="rgba(255,255,255,0.08)"/>
  <text x="450" y="26" fill="#e2e8f0" font-size="14" font-weight="600" text-anchor="middle">Lo que leyó: no es un giro</text>
  <text x="450" y="44" fill="#94a3b8" font-size="11.5" text-anchor="middle">las notas de cada token resumen las palabras anteriores</text>
  <g font-size="11.5" text-anchor="middle" fill="#e2e8f0">
    <rect x="318" y="92" width="40" height="24" rx="4" fill="#1f2937" stroke="#64748b"/><text x="338" y="108">La</text>
    <rect x="363" y="92" width="52" height="24" rx="4" fill="#1f2937" stroke="#64748b"/><text x="389" y="108">capital</text>
    <rect x="420" y="92" width="26" height="24" rx="4" fill="#1f2937" stroke="#64748b"/><text x="433" y="108">de</text>
    <rect x="451" y="92" width="52" height="24" rx="4" fill="#1f2937" stroke="#64748b"/><text x="477" y="108">Francia</text>
    <rect x="508" y="92" width="24" height="24" rx="4" fill="#1f2937" stroke="#64748b"/><text x="520" y="108">es</text>
    <rect x="537" y="92" width="48" height="24" rx="4" fill="#0f2a2a" stroke="#2dd4bf"/><text x="561" y="108">París</text>
  </g>
  <g class="pfx-attn" fill="none" stroke="#2dd4bf" stroke-width="1.6">
    <path d="M561 92 C 520 58, 380 58, 338 92"/><path d="M561 92 C 530 66, 420 66, 389 92"/><path d="M561 92 C 535 72, 500 72, 477 92"/><path d="M561 92 C 550 80, 530 80, 520 92"/>
  </g>
  <text x="451" y="136" fill="#94a3b8" font-size="10.5" text-anchor="middle">en contexto: «París» miró las palabras anteriores</text>
  <rect x="425" y="166" width="52" height="26" rx="4" fill="#2a1f0a" stroke="#f59e0b"/><text x="451" y="183" fill="#e2e8f0" font-size="11.5" text-anchor="middle">París</text>
  <text x="451" y="210" fill="#94a3b8" font-size="10.5" text-anchor="middle">cacheada sola: no tenía nada delante que mirar</text>
  <text x="450" y="268" fill="#fbbf24" font-size="12" text-anchor="middle">ningún giro añade lo que nunca leyó</text>
  <text x="450" y="285" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="600">solo recalcular lo arregla</text>
</svg>
<figcaption>La posición es un giro, así que una clave cacheada se puede mover a cualquier sitio de forma exacta. Lo que un token leyó antes está dentro de sus notas, y ningún giro lo pone ahí.</figcaption>
</figure>

Los dos efectos se ven dentro del modelo. La siguiente figura compara, capa a capa, las notas de pasajes cacheados por separado con las que da el cálculo completo del mismo prompt. En la primera capa todavía no se ha leído nada, así que con la posición arreglada las notas cacheadas son exactas. Desde la segunda, cada capa ha leído la de debajo, y las notas cacheadas se desvían.

<figure class="pfx-fig">
<svg viewBox="0 0 600 330" role="img" aria-label="Distancia coseno media por capa entre claves y valores reutilizados y los reales en HotpotQA: arreglar la posición deja las claves en cero en la capa 0, pero desde la capa 1 claves y valores reutilizados se separan de los reales, y los valores son idénticos con y sin el arreglo de posición." xmlns="http://www.w3.org/2000/svg" style="font-family:Inter,system-ui,sans-serif"><line x1="60" y1="290" x2="580" y2="290" stroke="#64748b"/><line x1="60" y1="290" x2="60" y2="95" stroke="#64748b"/><text x="52" y="294.0" fill="#94a3b8" font-size="11" text-anchor="end">0.0</text><line x1="60" y1="290.0" x2="580" y2="290.0" stroke="rgba(255,255,255,0.06)"/><text x="52" y="250.66666666666666" fill="#94a3b8" font-size="11" text-anchor="end">0.1</text><line x1="60" y1="246.66666666666666" x2="580" y2="246.66666666666666" stroke="rgba(255,255,255,0.06)"/><text x="52" y="207.33333333333331" fill="#94a3b8" font-size="11" text-anchor="end">0.2</text><line x1="60" y1="203.33333333333331" x2="580" y2="203.33333333333331" stroke="rgba(255,255,255,0.06)"/><text x="52" y="164.0" fill="#94a3b8" font-size="11" text-anchor="end">0.3</text><line x1="60" y1="160.0" x2="580" y2="160.0" stroke="rgba(255,255,255,0.06)"/><text x="52" y="120.66666666666666" fill="#94a3b8" font-size="11" text-anchor="end">0.4</text><line x1="60" y1="116.66666666666666" x2="580" y2="116.66666666666666" stroke="rgba(255,255,255,0.06)"/><text x="60.0" y="306" fill="#94a3b8" font-size="11" text-anchor="middle">0</text><text x="134.28571428571428" y="306" fill="#94a3b8" font-size="11" text-anchor="middle">5</text><text x="208.57142857142858" y="306" fill="#94a3b8" font-size="11" text-anchor="middle">10</text><text x="282.8571428571429" y="306" fill="#94a3b8" font-size="11" text-anchor="middle">15</text><text x="357.14285714285717" y="306" fill="#94a3b8" font-size="11" text-anchor="middle">20</text><text x="431.42857142857144" y="306" fill="#94a3b8" font-size="11" text-anchor="middle">25</text><text x="505.7142857142857" y="306" fill="#94a3b8" font-size="11" text-anchor="middle">30</text><text x="580.0" y="306" fill="#94a3b8" font-size="11" text-anchor="middle">35</text><text x="320.0" y="324" fill="#94a3b8" font-size="12" text-anchor="middle">capa</text><text x="16" y="192.5" fill="#94a3b8" font-size="12" text-anchor="middle" transform="rotate(-90 16 192.5)">distancia al cálculo completo</text><polyline fill="none" stroke="#f59e0b" stroke-width="2.2" stroke-dasharray="5 4" points="60.0,286.7 74.9,218.9 89.7,169.4 104.6,119.4 119.4,95.0 134.3,169.1 149.1,96.5 164.0,142.3 178.9,114.4 193.7,95.0 208.6,139.4 223.4,128.0 238.3,146.3 253.1,112.1 268.0,113.4 282.9,110.7 297.7,125.8 312.6,155.7 327.4,203.9 342.3,162.5 357.1,216.6 372.0,172.3 386.9,160.1 401.7,134.5 416.6,105.4 431.4,135.4 446.3,128.4 461.1,266.4 476.0,125.7 490.9,180.9 505.7,126.1 520.6,146.9 535.4,162.4 550.3,174.9 565.1,137.1 580.0,183.7"/><polyline fill="none" stroke="#2dd4bf" stroke-width="2.2"  points="60.0,290.0 74.9,289.9 89.7,289.0 104.6,287.5 119.4,287.7 134.3,286.8 149.1,285.5 164.0,284.6 178.9,283.9 193.7,286.6 208.6,285.1 223.4,284.5 238.3,283.8 253.1,286.1 268.0,285.1 282.9,285.4 297.7,285.1 312.6,280.9 327.4,285.4 342.3,279.6 357.1,274.3 372.0,247.5 386.9,257.7 401.7,274.0 416.6,270.8 431.4,258.7 446.3,268.9 461.1,282.9 476.0,267.3 490.9,279.2 505.7,270.3 520.6,260.3 535.4,250.9 550.3,254.4 565.1,283.3 580.0,286.5"/><polyline fill="none" stroke="#5eead4" stroke-width="2.2" stroke-dasharray="2 3" points="60.0,290.0 74.9,288.7 89.7,286.2 104.6,285.8 119.4,285.4 134.3,275.3 149.1,280.1 164.0,275.3 178.9,283.0 193.7,281.6 208.6,280.6 223.4,277.6 238.3,280.6 253.1,281.0 268.0,280.4 282.9,278.1 297.7,277.1 312.6,267.5 327.4,268.4 342.3,261.3 357.1,244.7 372.0,253.1 386.9,257.0 401.7,253.9 416.6,262.7 431.4,269.5 446.3,251.7 461.1,261.0 476.0,266.5 490.9,267.1 505.7,275.3 520.6,269.5 535.4,281.1 550.3,279.6 565.1,269.3 580.0,274.0"/><line x1="80" y1="26" x2="108" y2="26" stroke="#f59e0b" stroke-width="2.2" stroke-dasharray="5 4"/><text x="116" y="30" fill="#e2e8f0" font-size="12">claves, posición sin arreglar</text><line x1="80" y1="46" x2="108" y2="46" stroke="#2dd4bf" stroke-width="2.2" /><text x="116" y="50" fill="#e2e8f0" font-size="12">claves, posición arreglada</text><line x1="80" y1="66" x2="108" y2="66" stroke="#5eead4" stroke-width="2.2" stroke-dasharray="2 3"/><text x="116" y="70" fill="#e2e8f0" font-size="12">valores (lo que el token leyó)</text></svg>
<figcaption>Arreglar la posición deja exacta la primera capa y el resto se sigue alejando de lo que el modelo calcula en contexto. Los valores son iguales con y sin el arreglo de posición, porque el giro solo toca las claves. Sin el arreglo las claves se alejan mucho y, aun así, como muestran los experimentos de abajo, la precisión fue la misma.</figcaption>
</figure>

**Conclusión de esta parte: el prefijo es la única reutilización en la que cada nota cacheada es exactamente la que el modelo calcularía.** Todo lo demás es una aproximación, y la pregunta pasa a ser cuánta precisión cuesta.

## Lo que ha probado la investigación

**Varios métodos reutilizan pasajes cacheados fuera de su sitio y parchean el daño, todos de forma aproximada.**

- [CacheBlend](https://arxiv.org/abs/2405.16444) (EuroSys 2025) gira las claves y recalcula el ~15 % de tokens cuyas notas más se desvían; dice que el primer token llega entre 2,2 y 3,3 veces antes que calculándolo todo. Es el único disponible en inferencia de código abierto, a través de [LMCache](https://docs.lmcache.ai/).
- [EPIC](https://arxiv.org/abs/2410.15332) (ICML 2025) recalcula solo los primeros tokens de cada pasaje, que acaparan la atención cuando un pasaje se cachea como si empezara el prompt.
- [APE](https://arxiv.org/abs/2502.05431) (ICLR 2025) pone un prefijo común delante de cada pasaje y reescala la atención. Mide que reutilizar pasajes cacheados sin ningún arreglo pierde un 49 % de la precisión en tareas [few-shot](https://en.wikipedia.org/wiki/Few-shot_learning), prompts que enseñan la tarea con ejemplos resueltos.
- [Block-Attention](https://arxiv.org/abs/2409.15355) (ICLR 2025) y [KVLink](https://arxiv.org/abs/2502.16002) reentrenan el modelo para que pasajes cacheados por separado funcionen juntos. El punto de partida de KVLink es la imagen más clara del problema: en Llama-3.1-8B, respondiendo [Natural Questions](https://github.com/google-research-datasets/natural-questions) a partir de diez documentos recuperados, el porcentaje de respuestas correctas baja del 71,3 % al 28,9 % cuando los documentos se cachean por separado y se pegan.

**Conclusión de esta parte: ninguna API ofrece nada de esto, porque la salida ya no es exactamente la que obtendrías sin caché.**

## El experimento

**Quería ver el hueco en un modelo yo mismo, y separar la parte que explica la posición de la que explica la lectura.** Usé [Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct), un modelo abierto pequeño que corre en dos de las GPU gratuitas de [Kaggle](https://www.kaggle.com/docs/notebooks), y escribí la reutilización desde cero sobre [Hugging Face Transformers](https://huggingface.co/docs/transformers/index). Antes de lanzar nada comprobé que es exacta donde debe serlo: un pasaje cacheado reutilizado en su posición original da exactamente la misma salida que calcularlo. El código, los tests y los resultados están [en GitHub](https://github.com/JaviMaligno/kv-cache-beyond-prefix).

Tres experimentos, cada uno con una pregunta:

| | Pregunta | Prueba |
|---|---|---|
| **A** | ¿Cuánto cuesta pegar pasajes cacheados, y qué lo recupera? | Preguntas sobre ~10 pasajes de Wikipedia, cada uno cacheado por separado |
| **B1** | ¿Importa *detrás de qué* se mueve un pasaje? | El mismo pasaje colocado primero, detrás del pasaje del que depende o detrás de otros ajenos |
| **B2** | ¿Y los ejemplos de un prompt few-shot? | 16 o 32 ejemplos resueltos, cada uno cacheado por separado |

## A: arreglar la posición no recupera nada

**Pregunta: cuando los pasajes se cachean por separado y se pegan, ¿cuánto se pierde, y qué arreglo lo devuelve?** La prueba usa 200 preguntas de [HotpotQA](https://hotpotqa.github.io/) y 200 de [2WikiMultihopQA](https://github.com/Alab-NII/2wikimultihop), dos benchmarks de preguntas «multi-hop» cuya respuesta necesita datos de dos de unos diez pasajes de Wikipedia (unos 5.500 tokens de contexto). La nota es el [F1](https://en.wikipedia.org/wiki/F-score), el solapamiento de palabras entre la respuesta del modelo y la correcta, de 0 a 1.

**Respuesta: pegar costó 0,20 de F1 en HotpotQA (0,50 → 0,30) y 0,10 en 2WikiMultihopQA (0,39 → 0,29), y arreglar la posición no lo cambió.** El modelo dio la misma respuesta que el cálculo completo solo en el 36 % y el 20 % de las preguntas.

<figure class="pfx-fig">
<svg viewBox="0 0 600 260" role="img" aria-label="F1 en preguntas multi-hop cuando los pasajes se cachean por separado y se pegan: pegarlos con la posición arreglada pierde 0,20 de F1 en HotpotQA y 0,10 en 2WikiMultihopQA; recalcular el 15 % de tokens que más se desvían recupera cerca de la mitad y de cuatro quintos de ese hueco." xmlns="http://www.w3.org/2000/svg" style="font-family:Inter,system-ui,sans-serif"><text x="155" y="28" fill="#e2e8f0" font-size="13" font-weight="600" text-anchor="middle">HotpotQA</text><text x="134" y="63" fill="#e2e8f0" font-size="11" text-anchor="end">pegado, posición arreglada</text><rect x="140" y="52" width="69.0" height="15" rx="2" fill="#f59e0b" opacity="0.9"/><text x="213.0" y="63" fill="#94a3b8" font-size="10.5">0.30 · 0 %</text><text x="134" y="93" fill="#e2e8f0" font-size="11" text-anchor="end">EPIC-lite (16)</text><rect x="140" y="82" width="78.6" height="15" rx="2" fill="#94a3b8" opacity="0.9"/><text x="222.6" y="93" fill="#94a3b8" font-size="10.5">0.35 · 2 %</text><text x="134" y="123" fill="#e2e8f0" font-size="11" text-anchor="end">prefijo común</text><rect x="140" y="112" width="76.9" height="15" rx="2" fill="#94a3b8" opacity="0.9"/><text x="220.9" y="123" fill="#94a3b8" font-size="10.5">0.34 · 0 %</text><text x="134" y="153" fill="#e2e8f0" font-size="11" text-anchor="end">CacheBlend-lite 5 %</text><rect x="140" y="142" width="84.3" height="15" rx="2" fill="#2dd4bf" opacity="0.9"/><text x="228.3" y="153" fill="#94a3b8" font-size="10.5">0.37 · 5 %</text><text x="134" y="183" fill="#e2e8f0" font-size="11" text-anchor="end">CacheBlend-lite 15 %</text><rect x="140" y="172" width="92.5" height="15" rx="2" fill="#2dd4bf" opacity="0.9"/><text x="236.5" y="183" fill="#94a3b8" font-size="10.5">0.41 · 15 %</text><text x="134" y="213" fill="#e2e8f0" font-size="11" text-anchor="end">cálculo completo</text><rect x="140" y="202" width="114.7" height="15" rx="2" fill="#64748b" opacity="0.9"/><text x="258.7" y="213" fill="#94a3b8" font-size="10.5">0.50</text><text x="445" y="28" fill="#e2e8f0" font-size="13" font-weight="600" text-anchor="middle">2WikiMultihopQA</text><text x="424" y="63" fill="#e2e8f0" font-size="11" text-anchor="end">pegado, posición arreglada</text><rect x="430" y="52" width="65.8" height="15" rx="2" fill="#f59e0b" opacity="0.9"/><text x="499.8" y="63" fill="#94a3b8" font-size="10.5">0.29 · 0 %</text><text x="424" y="93" fill="#e2e8f0" font-size="11" text-anchor="end">EPIC-lite (16)</text><rect x="430" y="82" width="63.2" height="15" rx="2" fill="#94a3b8" opacity="0.9"/><text x="497.2" y="93" fill="#94a3b8" font-size="10.5">0.28 · 3 %</text><text x="424" y="123" fill="#e2e8f0" font-size="11" text-anchor="end">prefijo común</text><rect x="430" y="112" width="62.8" height="15" rx="2" fill="#94a3b8" opacity="0.9"/><text x="496.8" y="123" fill="#94a3b8" font-size="10.5">0.28 · 0 %</text><text x="424" y="153" fill="#e2e8f0" font-size="11" text-anchor="end">CacheBlend-lite 5 %</text><rect x="430" y="142" width="69.4" height="15" rx="2" fill="#2dd4bf" opacity="0.9"/><text x="503.4" y="153" fill="#94a3b8" font-size="10.5">0.31 · 5 %</text><text x="424" y="183" fill="#e2e8f0" font-size="11" text-anchor="end">CacheBlend-lite 15 %</text><rect x="430" y="172" width="84.3" height="15" rx="2" fill="#2dd4bf" opacity="0.9"/><text x="518.3" y="183" fill="#94a3b8" font-size="10.5">0.37 · 15 %</text><text x="424" y="213" fill="#e2e8f0" font-size="11" text-anchor="end">cálculo completo</text><rect x="430" y="202" width="88.6" height="15" rx="2" fill="#64748b" opacity="0.9"/><text x="522.6" y="213" fill="#94a3b8" font-size="10.5">0.39</text><text x="300" y="248" fill="#94a3b8" font-size="11" text-anchor="middle">barra = F1 · etiqueta = F1 y parte del contexto recalculada</text></svg>
<figcaption>Arreglar la posición no recupera nada; parchear los primeros tokens de cada pasaje (EPIC-lite) o un prefijo común (APE-lite) apenas ayuda. Recalcular el 15 % de tokens cuyas notas más se desvían (CacheBlend-lite) recupera cerca de la mitad del hueco en HotpotQA y cuatro quintos en 2WikiMultihopQA.</figcaption>
</figure>

Lo que ayuda es recalcular tokens, elegidos por cuánto se han desviado sus notas: con el 15 % del contexto recalculado, el F1 vuelve a 0,41 y 0,37. Es un ahorro real frente a calcularlo todo, pero no es gratis, y no cierra el hueco.

La objeción obvia es que un modelo de 3B es flojo, y sus notas son bajas. Pero la comparación es pareada: mismo modelo, mismas preguntas, mismos tokens; solo cambia la caché. La caída es el coste de reutilizar, y los resultados publicados con modelos más grandes apuntan en la misma dirección.

## B1: detrás de qué va un pasaje importa un poco

**Pregunta: ¿pierde más un pasaje cacheado cuando lo que ahora tiene delante es texto que debería haber leído?** El pasaje con la respuesta se cachea una vez y se coloca primero, detrás del pasaje del que depende (el que dice de quién o de qué trata la pregunta) o detrás de pasajes ajenos.

**Respuesta: un poco, y solo como tendencia.** Colocado primero no perdió nada. Detrás del pasaje del que depende, o de uno relacionado, perdió entre 0,05 y 0,07 de F1; los pasajes ajenos intercalados no cambiaron nada. La diferencia no es lo bastante grande para sobrevivir a la corrección por el número de comparaciones que hice, así que la leo como la dirección que predice el mecanismo, no como un resultado.

## B2: los ejemplos few-shot son donde se rompe

**Pregunta: ¿qué pasa cuando las piezas cacheadas son los ejemplos resueltos de un prompt few-shot?** La prueba es [TREC](https://cogcomp.seas.upenn.edu/Data/QA/QC/), clasificar preguntas en seis tipos («¿pide un número, un lugar, una persona…?»), con 16 o 32 ejemplos en el prompt, cada uno cacheado por su cuenta, en tres órdenes distintos.

**Respuesta: la precisión se hunde, de 0,80 a 0,36 con 16 ejemplos y de 0,86 a 0,24 con 32, y el modelo deja de responder con el formato que enseñan los ejemplos.** Lo que la devuelve es darle a cada ejemplo el mismo principio: cachear cada uno detrás de la instrucción de la tarea mantiene 0,75 y 0,73.

<figure class="pfx-fig">
<svg viewBox="0 0 600 305" role="img" aria-label="Precisión en la clasificación de preguntas de TREC con 16 y 32 ejemplos cacheados uno a uno: pegarlos baja la precisión de 0,80 a 0,36 y de 0,86 a 0,24, mientras que cachear cada ejemplo detrás de la instrucción de la tarea mantiene 0,75 y 0,73." xmlns="http://www.w3.org/2000/svg" style="font-family:Inter,system-ui,sans-serif"><line x1="70" y1="230" x2="580" y2="230" stroke="rgba(255,255,255,0.06)"/><text x="62" y="234" fill="#94a3b8" font-size="11" text-anchor="end">0.00</text><line x1="70" y1="187.5" x2="580" y2="187.5" stroke="rgba(255,255,255,0.06)"/><text x="62" y="191.5" fill="#94a3b8" font-size="11" text-anchor="end">0.25</text><line x1="70" y1="145.0" x2="580" y2="145.0" stroke="rgba(255,255,255,0.06)"/><text x="62" y="149.0" fill="#94a3b8" font-size="11" text-anchor="end">0.50</text><line x1="70" y1="102.5" x2="580" y2="102.5" stroke="rgba(255,255,255,0.06)"/><text x="62" y="106.5" fill="#94a3b8" font-size="11" text-anchor="end">0.75</text><line x1="70" y1="60.0" x2="580" y2="60.0" stroke="rgba(255,255,255,0.06)"/><text x="62" y="64.0" fill="#94a3b8" font-size="11" text-anchor="end">1.00</text><text x="200" y="250" fill="#e2e8f0" font-size="12" text-anchor="middle">16 ejemplos</text><rect x="100" y="94.0" width="32" height="136.0" rx="2" fill="#64748b"/><text x="116" y="89.0" fill="#94a3b8" font-size="10" text-anchor="middle">0.80</text><rect x="142" y="168.8" width="32" height="61.2" rx="2" fill="#f59e0b"/><text x="158" y="163.8" fill="#94a3b8" font-size="10" text-anchor="middle">0.36</text><rect x="184" y="149.6" width="32" height="80.4" rx="2" fill="#94a3b8"/><text x="200" y="144.6" fill="#94a3b8" font-size="10" text-anchor="middle">0.47</text><rect x="226" y="110.7" width="32" height="119.3" rx="2" fill="#5eead4"/><text x="242" y="105.7" fill="#94a3b8" font-size="10" text-anchor="middle">0.70</text><rect x="268" y="102.3" width="32" height="127.7" rx="2" fill="#2dd4bf"/><text x="284" y="97.3" fill="#94a3b8" font-size="10" text-anchor="middle">0.75</text><text x="460" y="250" fill="#e2e8f0" font-size="12" text-anchor="middle">32 ejemplos</text><rect x="360" y="84.0" width="32" height="146.0" rx="2" fill="#64748b"/><text x="376" y="79.0" fill="#94a3b8" font-size="10" text-anchor="middle">0.86</text><rect x="402" y="188.5" width="32" height="41.5" rx="2" fill="#f59e0b"/><text x="418" y="183.5" fill="#94a3b8" font-size="10" text-anchor="middle">0.24</text><rect x="444" y="179.2" width="32" height="50.8" rx="2" fill="#94a3b8"/><text x="460" y="174.2" fill="#94a3b8" font-size="10" text-anchor="middle">0.30</text><rect x="486" y="119.0" width="32" height="111.0" rx="2" fill="#5eead4"/><text x="502" y="114.0" fill="#94a3b8" font-size="10" text-anchor="middle">0.65</text><rect x="528" y="106.2" width="32" height="123.8" rx="2" fill="#2dd4bf"/><text x="544" y="101.2" fill="#94a3b8" font-size="10" text-anchor="middle">0.73</text><rect x="70" y="257" width="10" height="10" fill="#64748b"/><text x="85" y="266" fill="#e2e8f0" font-size="11">cálculo completo</text><rect x="245" y="257" width="10" height="10" fill="#f59e0b"/><text x="260" y="266" fill="#e2e8f0" font-size="11">pegado, posición arreglada</text><rect x="420" y="257" width="10" height="10" fill="#94a3b8"/><text x="435" y="266" fill="#e2e8f0" font-size="11">CacheBlend-lite 15 %</text><rect x="70" y="275" width="10" height="10" fill="#5eead4"/><text x="85" y="284" fill="#e2e8f0" font-size="11">posiciones compartidas (tipo APE)</text><rect x="245" y="275" width="10" height="10" fill="#2dd4bf"/><text x="260" y="284" fill="#e2e8f0" font-size="11">instrucción delante de cada ejemplo</text><text x="16" y="145.0" fill="#94a3b8" font-size="12" text-anchor="middle" transform="rotate(-90 16 145.0)">precisión</text></svg>
<figcaption>Pegar ejemplos cacheados por separado pierde la mayor parte de la precisión, y más cuantos más ejemplos; CacheBlend-lite, que ayudaba con las preguntas, recupera poco. Cachear cada ejemplo detrás de la misma instrucción de la tarea mantiene casi toda.</figcaption>
</figure>

Los ejemplos few-shot están escritos para leerse en secuencia: cada uno dice «aquí va otro como el anterior». Un ejemplo cacheado solo nunca vio a los demás, y pierde justo eso.

## Intenté ir más allá del prefijo

**Con la causa en la mano, probé seis ideas para reutilizar más que el prefijo. Con los criterios que había fijado antes de lanzarlas, ninguna dio una ganancia aprovechable salvo reutilizar la lectura vieja, y esa solo dentro de una frontera.** Algunas de las otras sí acercaron la caché a la real sin que se notara en las respuestas. Todo esto es un solo modelo, Qwen2.5-3B-Instruct, en media precisión (fp16) y eligiendo siempre el token más probable, con el mismo montaje que arriba; las tablas completas están en [los resultados del repo](https://github.com/JaviMaligno/kv-cache-beyond-prefix/blob/new-methods/RESULTS.md).

**La que aguantó es reutilizar la lectura vieja cuando cambia un bloque en mitad del prompt.** Es el caso real de la API: instrucciones, una cabecera con la fecha y un ID de petición, documentos, pregunta. La cabecera cambia en cada llamada, y hoy todo lo que va detrás se recalcula. Dejé las notas de los documentos tal como las había calculado la llamada anterior, cuando leyeron la cabecera vieja, y recalculé solo la cabecera nueva: el 0,5 % del contexto. A diferencia de los pasajes del experimento A, estos no se cachearon solos; habían leído casi el mismo texto que ahora tienen delante.

**Un cambio corto del que no depende nada no costó nada que pudiera medir, pero esa prueba sola dice poco.** Con una cabecera de unos 30 tokens ajena a la pregunta, el F1 fue 0,450 frente a 0,451 del cálculo completo (169 preguntas de los dos benchmarks del experimento A), y la respuesta fue el mismo texto en el 98,8 % de ellas. Pero responder con el prompt viejo entero, cabecera vieja incluida, también dio casi las mismas respuestas (diferencia de F1 −0,007 [−0,023, +0,004], mismo texto en 164 de 169): una fecha y un ID apenas importan para estas preguntas. La prueba que informa es preguntar por el valor que cambió. Ahí la reutilización dio el valor nuevo en 199 de los 199 casos en que lo da el cálculo completo, y el viejo en 0 de 199. En seis cambios seguidos de la misma cabecera, con 45 preguntas, no pude detectar que la desviación aumentara.

**Con cambios más largos importa dónde va el bloque y qué dice, y mis datos no lo separan de su longitud.** Puesto en mitad de los documentos, un bloque sustituido de 800 tokens siguió dentro del margen que había fijado, ±0,03 de F1 (+0,003 [0,000, +0,010], mismo texto en 42 de 45 preguntas). Puesto delante de todos los documentos, 200 y 800 tokens mantuvieron el mismo texto en 29 y 30 de 45, y el F1 bajó 0,082 [−0,167, −0,016] con 800. Pero ahí el propio prompt viejo solo coincidía con el nuevo en 29 de 45, así que el texto sustituido importaba para la respuesta, y no puedo atribuir la pérdida solo a la longitud.

**Se rompe cuando el texto posterior depende del bloque.** Hice que los documentos dependieran de él: una línea que define un nombre en clave que ellos usan, o que dice cuál de las dos monedas de una factura cuenta. Con la lectura vieja reutilizada, salió la respuesta que correspondía a la línea vieja en 180 de 189 casos válidos (95 %); un caso es válido cuando el cálculo completo sigue la línea nueva y la caché vieja sin tocar, la vieja. Los dos números siguen a la vista en los documentos después del cambio, así que lo que persiste es la elección vieja entre ellos, no un valor que se haya borrado. Recalcular el 15 % de tokens que más se desvían, el arreglo que ayudaba en el experimento A, dejó 158 de 189: corrigió 23 respuestas viejas e introdujo 1, casi todo en un sentido del caso de las monedas (de 40 a 24 de 48). En una tercera familia, donde un documento del principio nombra a una persona y el cambio sustituye el nombre, el nombre viejo no salió en ninguno de 43 casos válidos, pero el modelo solo resolvía esa tarea más o menos la mitad de las veces, así que no saco conclusión de ella. Y 30 de los casos se habían usado en un piloto corto; sin ellos la cuenta es 163 de 171.

**El mecanismo ya está publicado; lo que añado es la frontera.** [PIE](https://arxiv.org/abs/2407.03157) corrige las posiciones de las claves cacheadas tras una edición en mitad de un fichero de código, y [PatchKV](https://arxiv.org/abs/2609.26219) repara la caché que queda detrás de un bloque editado del prompt. Mi medida es dónde deja de ser seguro reutilizarla tal cual en este modelo: sin coste medible con un cambio corto del que no depende nada, y la respuesta vieja en el 95 % de estos casos cuando algo sí depende.

Las otras cinco:

| Qué probé | Qué pasó |
|---|---|
| Recalcular las capas altas de todos los tokens, en vez de algunos tokens en todas las capas | A un coste parecido, contado como trabajo de token por capa y no como tiempo medido (0,167 frente a 0,174 del cálculo completo), F1 0,286 frente a 0,414 de recalcular el 15 % de los tokens sobre la misma caché: −0,128 [−0,197, −0,060] |
| Guardar una corrección por cada pareja de pasajes y combinarlas | Sumadas: F1 0,001 frente a 0,507 del cálculo completo, en HotpotQA con 10 párrafos. Promediadas: el error de las claves y los valores cacheados en las capas altas bajó a 0,53 y 0,63 del de la caché sin corregir, pero el F1 (0,445 frente a 0,401 de pegar sin más, +0,043 [−0,043, +0,132]) no se movió con claridad |
| Cachear cada pasaje detrás de un párrafo genérico de relleno, para que haya leído algo | No mostró beneficio: +0,019 de F1 [−0,023, +0,060] frente a cachearlo solo (308 preguntas) |
| Dejar que cada token atienda solo a sus enlaces más fuertes, con una prueba de qué filas no toca un cambio | Sobrevive entre el 1 % y el 3 % del trabajo que hay detrás del cambio; solo se puede probar que una fila no cambia en las dos primeras capas |
| Reconstruir la parte de cada capa que no es atención (el MLP) a partir de unas pocas neuronas | En una versión simplificada de la idea, con un cambio de cabecera: F1 0,076 y 0,069 con dos tamaños de la reconstrucción, frente a 0,547 del cálculo completo |

**Conclusión de esta parte: en estas pruebas, lo que decidió fue qué había leído cada trozo cacheado, y si eso seguía siendo lo que tenía delante.**

## Qué significa si llamas a modelos por API

**La regla del prefijo no es una limitación que a los proveedores se les olvidó quitar. Es la única reutilización que te da la misma salida; todo lo que va más allá cambia precisión por velocidad, en una medida que depende de cuánto necesita cada pieza saber lo que va antes.**

Así que las reglas prácticas siguen siendo las de la documentación, y ahora tienen un porqué:

- **Lo que nunca cambia va primero**: instrucciones, definiciones de herramientas, documentos de referencia. Fechas, IDs de petición, la pregunta del usuario y todo lo que cambia en cada llamada va al final. Un bloque que cambia puesto delante, como en mi agente, invalida todo lo que lleva detrás.
- **Congela las definiciones de herramientas y serialízalas siempre igual.** Algunos lenguajes ordenan las claves del JSON al azar, y eso rompe la caché sin cambiar una palabra.
- **Añade, no reescribas.** Editar o resumir turnos anteriores reinicia la reutilización desde ese punto.
- **Comprueba que superas el mínimo** (4.096 tokens en Claude Haiku 4.5, 1.024 en los modelos actuales de OpenAI) en los campos de uso (`cache_read_input_tokens`, `cached_tokens`). Por debajo no hay error, solo no hay descuento.

Si sirves tus propios modelos, la reutilización más allá del prefijo ya existe, CacheBlend en LMCache. Mídela en tu tarea antes de activarla: en este experimento el mismo método recuperó cuatro quintos del hueco en un dataset y poco en la clasificación few-shot.

---

*Código, tests de validación, resultados en bruto y el análisis: [github.com/JaviMaligno/kv-cache-beyond-prefix](https://github.com/JaviMaligno/kv-cache-beyond-prefix). Un solo modelo (Qwen2.5-3B-Instruct), contextos de hasta unos 6.000 tokens, reimplementaciones simplificadas de EPIC, APE y CacheBlend; el coste se cuenta como la parte de tokens recalculada, no como una aceleración medida.*
