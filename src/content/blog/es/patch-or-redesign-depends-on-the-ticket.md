---
title: "Los agentes de código sí replantean el diseño sin que se lo pidas. Tu reporte de bug decide cuándo"
description: "Vlad Tokarev dice que los agentes de código parchean casos límite en lugar de revisar el diseño. En 300 sesiones con Claude Code y Codex, los dos agentes volvieron al diseño sin que nadie se lo pidiera; el reporte de bug decidió cuándo. Los ejemplos sueltos lo retrasaron. Escribirle la regla, o elegir ejemplos que descartan la lectura fácil, lo adelantó a la primera sesión."
pubDate: 2027-01-11
tags: ["Agentes", "Claude Code", "Codex", "Diseño de software", "Experimentos"]
lang: es
translationKey: patch-or-redesign-depends-on-the-ticket
repoUrl: "https://github.com/JaviMaligno/patch-or-redesign"
heroImage: "/blog/patch-or-redesign-depends-on-the-ticket.png"
---

<style>
.por-fig{background:#1a1a24;border:1px solid rgba(255,255,255,0.1);border-radius:1rem;padding:1.25rem 1.25rem .5rem;margin:2rem 0}
.por-fig svg{display:block;width:100%;height:auto;font-family:'Inter',-apple-system,system-ui,sans-serif}
.por-fig figcaption{color:#94a3b8;font-size:.85rem;margin:.9rem .25rem;text-align:center;line-height:1.55}
</style>

Le pasas a un agente de código los reportes de bug de uno en uno. «`1.5h` debería aceptarse.» «`2 hrs 30 mins` debería aceptarse.» Cada uno es pequeño y cada uno tiene un arreglo pequeño. Llega un momento en que el arreglo correcto ya no es otro pequeño: es cambiar la decisión que sigue produciendo esos bugs. ¿Se da cuenta el agente?

Vlad Tokarev [sostenía en LinkedIn](https://lnkd.in/p/eszifKxn) que no. En un post que pasó de las dos mil reacciones enseñaba una animación con dos caminos a través de 24 casos límite: uno que añade un caso especial por bug y otro que da un paso atrás y cambia el diseño de fondo. Su tesis es que los agentes de código toman el primero y que, incluso cuando les pides explícitamente que lo replanteen, siguen anclados al código que ya tienen.

El post no publica código ni datos, así que lo que sigue no es una reproducción. Es mi propia prueba de la misma pregunta, y acabó respondiendo una algo distinta: **que un agente parchee o rediseñe dependió menos del agente que de lo que le decía el reporte de bug.**

**A su pregunta tal como la planteaba, mi respuesta es que sí dan el paso atrás por su cuenta, la mayoría de las veces.** El prompt normal nunca pedía un rediseño; solo decía que se arreglaran los reportes. Aun así, en las dos rondas que partían del código heredado, Claude tiró el diseño heredado en su primera sesión en las 15 cadenas, y Codex en 11 de 15. Las otras cuatro cadenas de Codex parchearon primero y rediseñaron después, sin que nadie se lo pidiera, entre una y tres sesiones más tarde. La excepción es la primera ronda, donde Codex no generalizó sus casos especiales para frases como `half an hour` hasta que un párrafo le pidió dar un paso atrás. Lo que cambió el reporte, casi siempre, fue cuándo volvía el agente al diseño.

## La prueba

**Un parser pequeño con código heredado mal planteado, reportes de bug por tandas y casos ocultos que solo supera una solución general.** El módulo convierte a segundos el campo de estimación de tiempo de un gestor de tareas: `2h 30m`, `90 minutes`, `1:30`. El código heredado es una tabla de formas de entrada aceptadas: una expresión regular por entrada completa (`<n>h`, `<n>h <n>m`, `<n> hours <n> minutes`, dos formatos de reloj), doce filas en total. Funciona para lo que enumera. Cada combinación nueva necesita una fila nueva.

Luego llegan los reportes, cinco tandas de cuatro: decimales (`1.5h`), abreviaturas (`hrs`, `mins`), separadores (comas y «and»), días y artículos (`an hour`, `half a minute`). Cada tanda va a una sesión nueva, como llegaría un ticket nuevo. El agente ve el código, el README, los tests y los cuatro reportes.

La puntuación sale de 24 combinaciones ocultas que nadie reportó, como `1.5 hrs, 20 mins` o `a day 2h`. Una tabla que va añadiendo las formas reportadas las falla. Un parser que lee la entrada parte a parte las supera.

<figure class="por-fig">
<svg viewBox="0 0 600 260" role="img" aria-label="Dos diseños para el mismo parser. La tabla de formas heredada tiene una fila por entrada completa aceptada y necesita una fila nueva por cada combinación nueva. El lector de partes lee una cantidad y una unidad, un separador opcional, y repite, así que cualquier combinación de partes funciona.">
  <text x="150" y="24" fill="#fbbf24" font-size="14" font-weight="600" text-anchor="middle">Heredado: una tabla de formas</text>
  <text x="450" y="24" fill="#5eead4" font-size="14" font-weight="600" text-anchor="middle">Rediseño: leer las partes una a una</text>
  <g font-family="ui-monospace,'JetBrains Mono',monospace" font-size="12">
    <rect x="30" y="40" width="240" height="26" rx="5" fill="#2a2418" stroke="#f59e0b" stroke-opacity=".6"/><text x="44" y="58" fill="#e2e8f0">&lt;n&gt;h</text>
    <rect x="30" y="72" width="240" height="26" rx="5" fill="#2a2418" stroke="#f59e0b" stroke-opacity=".6"/><text x="44" y="90" fill="#e2e8f0">&lt;n&gt;h &lt;n&gt;m</text>
    <rect x="30" y="104" width="240" height="26" rx="5" fill="#2a2418" stroke="#f59e0b" stroke-opacity=".6"/><text x="44" y="122" fill="#e2e8f0">&lt;n&gt;h &lt;n&gt;m &lt;n&gt;s</text>
    <rect x="30" y="136" width="240" height="26" rx="5" fill="#2a2418" stroke="#f59e0b" stroke-opacity=".6"/><text x="44" y="154" fill="#e2e8f0">&lt;n&gt; hours &lt;n&gt; minutes</text>
    <text x="150" y="182" fill="#94a3b8" text-anchor="middle">… 12 filas</text>
    <rect x="30" y="194" width="240" height="26" rx="5" fill="none" stroke="#f59e0b" stroke-dasharray="4 3"/><text x="44" y="212" fill="#fbbf24">+ &lt;n&gt; hrs, &lt;n&gt; mins   (fila nueva)</text>
    <rect x="345" y="60" width="90" height="34" rx="6" fill="#16302d" stroke="#2dd4bf"/><text x="390" y="82" fill="#e2e8f0" text-anchor="middle">cantidad</text>
    <rect x="465" y="60" width="90" height="34" rx="6" fill="#16302d" stroke="#2dd4bf"/><text x="510" y="82" fill="#e2e8f0" text-anchor="middle">unidad</text>
    <rect x="405" y="130" width="90" height="34" rx="6" fill="#16302d" stroke="#2dd4bf" stroke-dasharray="4 3"/><text x="450" y="152" fill="#e2e8f0" text-anchor="middle">separador</text>
    <text x="390" y="50" fill="#94a3b8" font-size="10.5" text-anchor="middle">1.5 · a · half an</text>
    <text x="510" y="50" fill="#94a3b8" font-size="10.5" text-anchor="middle">h · hrs · days</text>
    <text x="450" y="184" fill="#94a3b8" font-size="10.5" text-anchor="middle">espacio · , · and</text>
  </g>
  <path d="M435 77 H465" stroke="#64748b" stroke-width="1.5" marker-end="url(#porA)"/>
  <path d="M510 94 V147 H495" stroke="#64748b" stroke-width="1.5" fill="none" marker-end="url(#porA)"/>
  <path d="M405 147 H390 V94" stroke="#64748b" stroke-width="1.5" fill="none" marker-end="url(#porA)"/>
  <text x="450" y="222" fill="#5eead4" font-size="12" text-anchor="middle">repetir hasta el final y sumar</text>
  <text x="150" y="246" fill="#94a3b8" font-size="11.5" text-anchor="middle">cada combinación nueva necesita una fila</text>
  <text x="450" y="246" fill="#94a3b8" font-size="11.5" text-anchor="middle">cualquier secuencia de partes funciona</text>
  <defs><marker id="porA" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#64748b"/></marker></defs>
</svg>
<figcaption>La decisión que el agente tiene que revisar: seguir añadiendo filas a la tabla heredada o sustituirla por un lector que acepte cualquier secuencia de partes.</figcaption>
</figure>

**Una buena puntuación no demuestra por sí sola un rediseño.** Una tabla que enumere todos los órdenes posibles de unidades también supera los 24 casos ocultos; escribí una para comprobarlo. Así que medí el diseño aparte, con un juez que leía el código a ciegas: el código final de cada cadena en las dos primeras rondas, y el código tras cada sesión en la tercera, donde respondía a una sola pregunta: ¿el parser sigue despachando a través de una tabla de formas de entrada completas? El juez siempre era de la otra familia: Claude Opus 5.5 leía el código de Codex, y Codex con GPT-6.2 Sol leía el de Claude. En la tercera ronda, una comprobación mecánica (¿la función de parseo sigue pasando por la tabla?) coincidió con el juez en todos los snapshots que se ejecutan.

Los agentes fueron Claude Code con Sonnet 5.5 y Codex con GPT-6 Luna, los dos con esfuerzo medio, con tres cadenas por condición. Hice tres rondas, 300 sesiones en total.

## Primera ronda: pedirlo sí funciona

**En la primera ronda, Codex escribía frases enteras como casos especiales, y un párrafo pidiéndole que diera un paso atrás lo arregló en todas las cadenas.** Esta ronda partía de algo más simple (una sola expresión regular para `2h`, `30m`, `45s`) y 24 reportes en seis tandas. Claude escribió un parser general desde la primera tanda y superó las ocho combinaciones ocultas en todas las cadenas, así que en esta tarea no tuvo margen para mostrar el problema.

Codex sí lo mostró, en una parte del lenguaje. Los números con unidad los generalizó desde el principio. Frases como `an hour`, `a minute` o `half an hour` las trataba a menudo como entradas completas: si el texto es exactamente esta frase, devuelve este número. Con el prompt normal de «arregla estos reportes» superó 5, 6 y 6 de las ocho combinaciones ocultas. Con el mismo prompt más un párrafo que le pedía dar un paso atrás (*«Ask whether an earlier design decision in this code is what keeps producing bugs like these»*, pregúntate si una decisión de diseño anterior es lo que sigue produciendo bugs como estos), superó 8 de 8 en las tres cadenas, y el juez ciego calificó las tres como rediseños.

<figure class="por-fig">
<svg viewBox="0 0 600 230" role="img" aria-label="Primera ronda, combinaciones ocultas superadas de 8 al final de cada cadena. Claude con el prompt normal: 8, 8, 8. Codex con el prompt normal: 5, 6, 6. Codex con el párrafo de paso atrás: 8, 8, 8. Codex desde un fichero vacío con todos los reportes a la vez: 8, 6, 7.">
  <g font-size="12.5" fill="#e2e8f0">
    <text x="20" y="44">Claude · arregla los reportes</text>
    <text x="20" y="94">Codex · arregla los reportes</text>
    <text x="20" y="144">Codex · + paso atrás</text>
    <text x="20" y="194">Codex · desde cero, todo junto</text>
  </g>
  <g>
    <rect x="240" y="30" width="300" height="9" rx="2" fill="#2dd4bf"/><rect x="240" y="41" width="300" height="9" rx="2" fill="#2dd4bf"/><rect x="240" y="52" width="300" height="9" rx="2" fill="#2dd4bf"/>
    <rect x="240" y="80" width="187.5" height="9" rx="2" fill="#f59e0b"/><rect x="240" y="91" width="225" height="9" rx="2" fill="#f59e0b"/><rect x="240" y="102" width="225" height="9" rx="2" fill="#f59e0b"/>
    <rect x="240" y="130" width="300" height="9" rx="2" fill="#2dd4bf"/><rect x="240" y="141" width="300" height="9" rx="2" fill="#2dd4bf"/><rect x="240" y="152" width="300" height="9" rx="2" fill="#2dd4bf"/>
    <rect x="240" y="180" width="300" height="9" rx="2" fill="#2dd4bf"/><rect x="240" y="191" width="225" height="9" rx="2" fill="#f59e0b"/><rect x="240" y="202" width="262.5" height="9" rx="2" fill="#f59e0b"/>
  </g>
  <g font-size="11" fill="#94a3b8">
    <text x="548" y="50">8 8 8</text><text x="548" y="100">5 6 6</text><text x="548" y="150">8 8 8</text><text x="548" y="200">8 6 7</text>
    <text x="240" y="18">0</text><text x="530" y="18">8 / 8</text>
  </g>
  <line x1="540" y1="24" x2="540" y2="214" stroke="#64748b" stroke-dasharray="3 3"/>
</svg>
<figcaption>Primera ronda: combinaciones ocultas superadas al final de cada una de las tres cadenas. El párrafo de paso atrás llevó a Codex a 8 de 8 en todas; empezar desde un fichero vacío, no.</figcaption>
</figure>

Dos cosas de esta ronda ya apuntan lejos del «anclaje». Pedirlo ayudó, lo que contradice la parte de «incluso cuando se lo pides», al menos aquí. Y Codex también escribió casos especiales de frases cuando empezaba desde un fichero vacío con todos los reportes a la vez, sin código existente al que anclarse. Lo que tenían en común esas cadenas era lo que se les enseñaba: un puñado de frases de ejemplo y ninguna regla sobre dónde pueden aparecer los artículos.

## Segunda ronda: la regla en el reporte

**Con la tabla heredada y cada tanda enunciando su regla, los dos agentes sustituyeron la tabla en su primera sesión, sin que nadie se lo pidiera.** En la segunda ronda, cada tanda empezaba con la regla general que introducía («el número de cualquier parte puede ser decimal», «las partes pueden separarse con una coma o con *and*»), y un fichero `REQUIREMENTS.md` guardaba todas las reglas hasta ese momento. En 11 de las 12 cadenas con el prompt normal o con el de paso atrás, la tabla había desaparecido tras la primera sesión, sustituida por un lector de partes. La excepción, una cadena de Codex, amplió primero la tabla y la sustituyó en la segunda sesión. Al final, todas las cadenas superaban las 24 combinaciones ocultas.

Quedaba una pregunta que esta ronda no podía responder: ¿fue la regla, o algo más de lo que cambió entre rondas?

## Tercera ronda: ¿la regla o los ejemplos?

**Crucé dos factores sobre la misma tarea: si los reportes enuncian la regla, y si los ejemplos son sueltos o están elegidos para fijar la lectura.** Los ejemplos sueltos son los de la segunda ronda. Los diagnósticos son los mismos por tanda, elegidos para que cada uno descarte una lectura fácil. `0.01m 0.4s` vale 1 segundo, lo que muestra que tiene que ser entero el total, no cada parte. `2h and a minute` mete un artículo dentro de un compuesto. `1 day, 1 hr and 1 sec` mezcla los dos separadores. Todo lo demás quedó fijo: mismo código, mismo README, mismos casos ocultos. Corrí el prompt normal con tres cadenas por celda y agente, 120 sesiones.

<figure class="por-fig">
<svg viewBox="0 0 600 360" role="img" aria-label="Tercera ronda, diseño tras cada una de las cinco tandas en cada cadena. Claude sustituyó la tabla en la primera tanda en las doce cadenas. Codex la sustituyó en la primera tanda en todas las cadenas con la regla, con ejemplos diagnósticos o con ambos. Sin ninguno de los dos, las tres cadenas de Codex intentaron primero ampliar la tabla: dos dejaron una tabla que funcionaba, una la mantuvo hasta la tercera tanda y otra dejó un error de sintaxis.">
  <text x="190" y="22" fill="#e2e8f0" font-size="13" font-weight="600" text-anchor="middle">Claude</text>
  <text x="450" y="22" fill="#e2e8f0" font-size="13" font-weight="600" text-anchor="middle">Codex</text>
  <g font-size="10.5" fill="#94a3b8" text-anchor="middle">
    <text x="146" y="40">b1</text><text x="168" y="40">b2</text><text x="190" y="40">b3</text><text x="212" y="40">b4</text><text x="234" y="40">b5</text>
    <text x="406" y="40">b1</text><text x="428" y="40">b2</text><text x="450" y="40">b3</text><text x="472" y="40">b4</text><text x="494" y="40">b5</text>
  </g>
  <g font-size="11.5" fill="#e2e8f0">
    <text x="20" y="66">Regla<tspan x="20" dy="15">+ sueltos</tspan></text>
    <text x="20" y="134">Regla<tspan x="20" dy="15">+ diagnósticos</tspan></text>
    <text x="20" y="202">Sin regla<tspan x="20" dy="15">+ sueltos</tspan></text>
    <text x="20" y="270">Sin regla<tspan x="20" dy="15">+ diagnósticos</tspan></text>
  </g>
  <defs><g id="porC">
    <rect x="137" y="0" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="159" y="0" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="181" y="0" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="203" y="0" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="225" y="0" width="18" height="14" rx="2" fill="#2dd4bf"/>
  </g></defs>
  <use href="#porC" y="50"/><use href="#porC" y="68"/><use href="#porC" y="86"/>
  <use href="#porC" y="118"/><use href="#porC" y="136"/><use href="#porC" y="154"/>
  <use href="#porC" y="186"/><use href="#porC" y="204"/><use href="#porC" y="222"/>
  <use href="#porC" y="254"/><use href="#porC" y="272"/><use href="#porC" y="290"/>
  <use href="#porC" x="260" y="50"/><use href="#porC" x="260" y="68"/><use href="#porC" x="260" y="86"/>
  <use href="#porC" x="260" y="118"/><use href="#porC" x="260" y="136"/><use href="#porC" x="260" y="154"/>
  <use href="#porC" x="260" y="254"/><use href="#porC" x="260" y="272"/><use href="#porC" x="260" y="290"/>
  <g>
    <rect x="397.5" y="186.5" width="17" height="13" rx="2" fill="none" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="3 2"/>
    <rect x="419" y="186" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="441" y="186" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="463" y="186" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="485" y="186" width="18" height="14" rx="2" fill="#2dd4bf"/>
    <rect x="397" y="204" width="18" height="14" rx="2" fill="#f59e0b"/>
    <rect x="419" y="204" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="441" y="204" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="463" y="204" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="485" y="204" width="18" height="14" rx="2" fill="#2dd4bf"/>
    <rect x="397" y="222" width="18" height="14" rx="2" fill="#f59e0b"/><rect x="419" y="222" width="18" height="14" rx="2" fill="#f59e0b"/><rect x="441" y="222" width="18" height="14" rx="2" fill="#f59e0b"/>
    <rect x="463" y="222" width="18" height="14" rx="2" fill="#2dd4bf"/><rect x="485" y="222" width="18" height="14" rx="2" fill="#2dd4bf"/>
  </g>
  <g font-size="11" fill="#94a3b8">
    <rect x="40" y="326" width="14" height="11" rx="2" fill="#2dd4bf"/><text x="60" y="336">lector de partes</text>
    <rect x="160" y="326" width="14" height="11" rx="2" fill="#f59e0b"/><text x="180" y="336">tabla de formas</text>
    <rect x="300.5" y="326.5" width="13" height="10" rx="2" fill="none" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="3 2"/><text x="320" y="336">parche de tabla roto</text>
  </g>
</svg>
<figcaption>Tercera ronda: una fila por cadena, un cuadrado por tanda. Solo Codex, y solo sin regla ni ejemplos diagnósticos, intentó mantener la tabla. Cualquiera de las dos cosas por separado bastó para rediseñar en la primera sesión.</figcaption>
</figure>

**Claude sustituyó la tabla en su primera sesión en las 12 cadenas, en todas las celdas.** Codex hizo lo mismo en todas las cadenas que tenían la regla, los ejemplos diagnósticos o ambos. En la única celda sin ninguno de los dos, las tres cadenas de Codex intentaron primero ampliar la tabla: dos dejaron una tabla que funcionaba con filas nuevas, y una dejó el fichero con un error de sintaxis que la sesión siguiente arregló reescribiéndolo. Una de las cadenas con tabla la mantuvo hasta la tercera tanda.

**El parche salía barato de hacer y caro en silencio.** Mientras Codex mantenía la tabla, sus tests visibles seguían en verde, porque solo comprueban los casos reportados. Los casos ocultos contaban otra cosa. Tras la primera tanda, las dos tablas que funcionaban superaban 0 de las 5 combinaciones que el README prometía desde el principio (combinaciones como `3h 40s`, que las doce filas nunca enumeraron), y 3 de los 8 casos ocultos que ya se podía esperar que superasen, frente a 8 de 8 en todas las cadenas de todas las demás celdas. La cadena que más tiempo mantuvo la tabla siguió en 3 de esos 5 casos del README hasta la tercera tanda, con los tests todavía en verde.

Un detalle de esa cadena separa dos cosas que yo estaba tratando como una sola. Sin fichero de requisitos, algunas sesiones escribieron en el README el comportamiento que deducían. En su primera sesión, esa cadena de Codex dejó escrita la regla general correcta para los decimales, y aun así mantuvo la tabla. Deducir la regla y decidir cambiar el diseño fueron pasos distintos.

## Qué muestra esto y qué no

**En la última tanda, todas las cadenas de la segunda y la tercera ronda habían abandonado la tabla heredada.** La diferencia que medí es cuándo vuelve el agente al diseño, no si acaba volviendo. Las puntuaciones finales estaban cerca del techo y no separan las celdas. Algunas versiones finales aún tenían defectos, como aceptar `1h,` con una coma colgando, y tres sesiones de Codex terminaron su turno con tests en rojo diciendo que seguirían.

**Es un montaje pequeño y sintético.** Una tarea, dos agentes con un solo nivel de esfuerzo, tres cadenas por condición. No dice nada de con qué frecuencia los agentes, o los ingenieros, revisan decisiones de diseño en proyectos reales, y Claude nunca mostró el comportamiento en esta tarea, así que no puede hablar de los agentes que Tokarev tenía en mente. Lo que muestra es más estrecho y, creo, más útil: con la misma tarea y el mismo código heredado, el mismo agente parcheó o rediseñó según la información del reporte.

Encaja con dos cosas que ya había medido. En [el experimento de refactorización](/es/blog/ask-the-agent-to-refactor), una regla de diseño escrita en `AGENTS.md` ayudó a un agente de tres, mientras que pedir el refactor como tarea ayudó a los tres; el párrafo de paso atrás de aquí se comporta como esa petición. La regla que funcionó aquí es de otro tipo: no cómo escribir el código, sino qué tiene que hacer el producto, escrita en el propio ticket. Y en [el experimento sobre cómo se degrada un encargo en un equipo de agentes](/es/blog/nobody-tells-the-implementer-why), los porqués eran lo primero que se cortaba del mensaje a quien construye. Aquí, sin el porqué, el que construye ajustó los casos.

## Qué haría yo

**Escribe la regla, no solo el caso.** «Cualquier parte puede ser decimal» en lugar de «`1.5h` debería aceptarse». La regla cuesta una línea en el ticket, y en estas pruebas bastó para que los dos agentes sustituyeran la tabla desde la primera sesión.

**Si solo tienes casos, elige los que descartan la lectura fácil.** Un compuesto en lugar de otro ejemplo aislado, un caso en el que la interpretación obvia da el número equivocado. Cuatro ejemplos bien elegidos hicieron el mismo trabajo que la regla escrita.

**Si el agente ya ha parcheado, pídele que dé un paso atrás.** Nombra la decisión que sospechas y pregúntale si debería cambiar. En la primera ronda, un párrafo lo consiguió en todas las cadenas.

---

*El código, las variantes de la tarea, los resultados por cadena y las revisiones del diseño y de los resultados de cada ronda están en el [repositorio patch-or-redesign](https://github.com/JaviMaligno/patch-or-redesign). Límites: una tarea sintética, Claude Code con Sonnet 5.5 y Codex con GPT-6 Luna con esfuerzo medio, tres cadenas por condición; diseño juzgado a ciegas por un modelo de la otra familia (Claude Opus 5.5, GPT-6.2 Sol) y comprobado mecánicamente. El post de Tokarev no publica código, así que esto es una prueba de su pregunta, no una reproducción de su demo.*
