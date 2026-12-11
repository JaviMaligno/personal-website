---
title: "A veces el modelo pequeño sale más barato. Pero ¿qué lo decide?"
description: "En Conecta 4, Claude Haiku escribiendo las reglas una vez y dejando jugar a un algoritmo de búsqueda salió miles de veces más barato por victoria que Sonnet y Opus. Con una regla rara ausente, un modelo que pasaba todas las pruebas seguía perdiendo; en una tarea real de Terminal-Bench no conseguí construir uno. Lo que decide es si las reglas se pueden escribir."
pubDate: 2027-01-05
tags: ["IA", "LLM", "Economía", "Agentes", "World Models"]
lang: es
translationKey: sometimes-the-small-model-is-cheaper
heroImage: "/blog/sometimes-the-small-model-is-cheaper.png"
repoUrl: "https://github.com/JaviMaligno/code-world-models/tree/exp/claude-cost-per-win"
---

<style>
.ssm-fig { margin: 2rem 0; }
.ssm-fig svg { width: 100%; height: auto; display: block; background: #1a1a24; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; }
.ssm-fig figcaption { color: #94a3b8; font-size: 0.9rem; margin-top: 0.6rem; line-height: 1.5; }
</style>

En [el artículo anterior](/es/blog/the-bigger-model-can-be-cheaper), el modelo grande y más caro a veces salía más barato por tarea terminada, porque gastaba muchos menos tokens para llegar. Este mira el otro lado: darle al modelo pequeño un modelo de su mundo, para que el trabajo lo haga código normal en lugar de una llamada de pago en cada paso.

Lo probé en tres sitios. Una vez funcionó de forma espectacular. Otra, el modelo pasó todas las comprobaciones y aun así perdió. Y en la tercera no conseguí un modelo utilizable. La respuesta es «a veces», y lo interesante es qué lo decide.

## La idea: escribir el mundo una vez y dejar que juegue la búsqueda

**Un code world model son las reglas de un entorno escritas como programa, para que un planificador clásico pueda mirar hacia delante sin llamar a un modelo de lenguaje.** La idea viene de [Code World Models for General Game Playing](https://arxiv.org/abs/2510.04542), de DeepMind. En vez de pedirle a un modelo que elija cada jugada, le pides una vez que escriba el juego en Python (jugadas legales, qué hace cada una, quién ha ganado). Después [Monte Carlo Tree Search](https://es.wikipedia.org/wiki/B%C3%BAsqueda_de_%C3%A1rbol_Monte_Carlo) (MCTS), un algoritmo que prueba muchas continuaciones y elige la mejor, juega sobre ese programa. Pasé parte del verano con esto y escribí [un paper sobre dónde se rompe](/es/blog/verified-world-model-still-loses).

El argumento de coste es sencillo. Un modelo que juega directamente paga una llamada en cada jugada. Un modelo que escribe las reglas paga una vez; después, cada partida es CPU.

## Sí: Conecta 4

**En Conecta 4, Haiku escribiendo las reglas una vez y MCTS jugando con ellas costó una fracción de céntimo por victoria. Sonnet y Opus eligiendo cada jugada costaron 58 y 75 céntimos.** Esta es una partida real de la tanda, el jugador con world model contra Opus:

<figure class="ssm-fig">
<img src="/blog/sometimes-the-small-model-is-cheaper-game-es.gif" width="900" height="600" loading="lazy" style="width:100%;height:auto;display:block;border-radius:8px" alt="Una partida de Conecta 4 reproducida jugada a jugada: las reglas de Haiku más MCTS ganan a Opus 5.5 en 18 jugadas; Opus pagó 0,18 $ por sus 9 jugadas.">
<figcaption>Partida 2 de las 30 que el jugador con world model jugó directamente contra Opus 5.5, reconstruida a partir de los registros de la tanda (la reconstrucción acaba con el ganador y la duración registrados). En las 30 ganó a Opus 17–12 con un empate, y a Sonnet 23–7.</figcaption>
</figure>

El montaje, pensado para que la comparación pudiera salir mal:

- **El brazo del world model.** Claude Haiku 5.5, el modelo más pequeño actual de Anthropic, con su esfuerzo por defecto, escribe Conecta 4 en Python a partir del texto de las reglas. Construí cinco versiones independientes y comprobé cada una contra el juego real en 3.300 posiciones nuevas, incluidas las que visita un planificador fuerte. Las cinco pasaron al primer intento. MCTS con 400 simulaciones por jugada juega sobre ellas.
- **Los brazos directos.** Sonnet 5.5 (esfuerzo high) y Opus 5.5 (medium) eligen cada jugada, con las reglas completas, un tablero etiquetado, las jugadas legales y un reintento. El esfuerzo de cada uno lo elegí antes, con doce problemas reservados.
- **El rival y la factura.** 100 partidas por brazo contra MCTS con 200 simulaciones sobre las reglas verdaderas, con los asientos cambiados por parejas. Las llamadas pasaron por mi suscripción de Claude Code; valoré los tokens a precios de lista de la API de Anthropic, llamadas fallidas incluidas. Escribir las reglas costó unos 0,003 \$ por versión, repartidos entre sus 30 partidas.

<figure class="ssm-fig">
<svg viewBox="0 0 600 340" role="img" aria-label="Conecta 4 contra MCTS-200, victorias de 100 frente a coste por victoria en escala logarítmica. Haiku escribiendo un world model: 63 victorias a 0,016 céntimos por victoria. Haiku medium jugando directo: 23 victorias a 3,6 céntimos. Haiku max: 98 victorias a 39 céntimos o más. Sonnet high: 39 victorias a 58 céntimos. Opus medium: 44 victorias a 75 céntimos.">
  <g font-family="system-ui, sans-serif">
    <text x="20" y="26" fill="#f8fafc" font-size="15" font-weight="600">Conecta 4 vs MCTS-200: victorias frente a coste por victoria</text>
    <rect x="60" y="60" width="500" height="230" fill="none" stroke="rgba(255,255,255,0.1)"/>
    <g stroke="rgba(255,255,255,0.06)">
      <line x1="185" y1="60" x2="185" y2="290"/><line x1="310" y1="60" x2="310" y2="290"/><line x1="435" y1="60" x2="435" y2="290"/>
      <line x1="60" y1="180" x2="560" y2="180"/>
    </g>
    <g font-size="10" fill="#94a3b8">
      <text x="54" y="74" text-anchor="end">100</text><text x="54" y="184" text-anchor="end">50</text><text x="54" y="294" text-anchor="end">0</text>
      <text x="60" y="306" text-anchor="middle">0,0001 $</text><text x="185" y="306" text-anchor="middle">0,001 $</text><text x="310" y="306" text-anchor="middle">0,01 $</text><text x="435" y="306" text-anchor="middle">0,10 $</text><text x="560" y="306" text-anchor="middle">1 $</text>
      <text x="310" y="326" text-anchor="middle">coste por victoria, precios de lista de la API (escala log)</text>
      <text x="22" y="175" transform="rotate(-90 22 175)" text-anchor="middle">victorias de 100</text>
    </g>
    <g font-size="11">
      <circle cx="86" cy="151" r="7" fill="#2dd4bf"/>
      <text x="98" y="140" fill="#5eead4">Haiku escribe las reglas + MCTS</text>
      <text x="98" y="155" fill="#5eead4">63 victorias · 0,00016 $</text>
      <circle cx="379" cy="239" r="6" fill="#94a3b8"/>
      <text x="370" y="262" fill="#e2e8f0" text-anchor="end">Haiku medium, directo · 23 · 0,036 $</text>
      <circle cx="509" cy="74" r="6" fill="#94a3b8"/>
      <text x="498" y="78" fill="#e2e8f0" text-anchor="end">Haiku max, directo · 98 · ≥ 0,39 $</text>
      <circle cx="530" cy="204" r="6" fill="#f59e0b"/>
      <text x="520" y="222" fill="#fbbf24" text-anchor="end">Sonnet high · 39 · 0,58 $</text>
      <circle cx="546" cy="193" r="6" fill="#f59e0b"/>
      <text x="536" y="186" fill="#fbbf24" text-anchor="end">Opus medium · 44 · 0,75 $</text>
    </g>
  </g>
</svg>
<figcaption>Arriba y a la izquierda es mejor. El brazo del world model sale más de 3.000 veces más barato por victoria que Sonnet y Opus, y gana más. Haiku con esfuerzo max jugando directo gana casi todo, a precio de modelo grande.</figcaption>
</figure>

| Conecta 4, 100 partidas vs MCTS-200 | Coste por victoria | Victorias–empates–derrotas |
|---|---:|---:|
| Haiku escribe las reglas, juega MCTS | 0,00016 \$ | 63–3–34 |
| Sonnet 5.5 high, directo | 0,58 \$ | 39–3–58 |
| Opus 5.5 medium, directo | 0,75 \$ | 44–0–56 |
| Haiku 5.5 medium, directo | 0,036 \$ | 23–1–76 |
| Haiku 5.5 max, directo | 0,39 \$ o más | 98–0–2 |

**Aguantó todas las comprobaciones que había fijado de antemano.** El intervalo al 95 % de cuánto más paga Sonnet por victoria va de 0,40 \$ a 0,94 \$, y el de Opus de 0,58 \$ a 0,99 \$. Los dos siguen muy por encima de cero si quito cualquiera de las cinco versiones, o si cuento toda partida rejugada en contra del lado más barato. Incluso usada para una sola partida, una versión saldría a medio céntimo por victoria.

**El programa de Haiku jugó exactamente como el juego real.** MCTS sobre las reglas verdaderas, que corrí como control, sacó las mismas 63 victorias, 3 empates y 34 derrotas, partida por partida. La fuerza viene de la búsqueda; Haiku solo tenía que traducir bien las reglas. En el tres en raya, la comprobación secundaria, el world model volvió a ser el más barato por victoria.

## La objeción: Haiku con esfuerzo max lo gana casi todo

**Haiku 5.5 con esfuerzo max, eligiendo él cada jugada, ganó 98 de 100, pero cada victoria costó al menos 0,39 \$, unas 2.400 veces lo del world model.** Es el jugador más fuerte de la tabla y el caso más claro de lo que decía [el artículo anterior](/es/blog/the-bigger-model-can-be-cheaper): el esfuerzo es parte del precio. Con esfuerzo medium, el mismo modelo ganó 23. Si necesitas ganar lo máximo y el coste no importa, es la respuesta. Si necesitas victorias baratas, no.

Esa fila fue también la más difícil de correr. Haiku con esfuerzo max puede pensar cientos de miles de tokens en una jugada, y una partida se reinició 14 veces sin terminar con mis límites de 1.800 segundos por llamada y 2.700 por jugada. El 9 de diciembre los subí a 5.400 y 8.100 segundos para las 15 últimas partidas de esa tanda, y dejé el cambio fechado en el documento de diseño; dos de las llamadas que salieron bien después tardaron unos 2.100 segundos, más que el tope original. El precio apenas se movió: 0,37 \$ por victoria antes del cambio, 0,50 \$ después. En total, 27 de sus 100 partidas hubo que rejugarlas tras timeouts o interrupciones, y 50 de sus llamadas no tienen coste registrado, así que 0,39 \$ es un mínimo. Con tantas rejugadas no la tomo como una comparación limpia frente al world model, aunque la diferencia sea enorme.

**Sonnet con esfuerzo max no jugó.** Se habría llevado cerca del 80 % del presupuesto, unos 770 \$ en vez de 149 \$ a precios de lista, así que lo quité antes de cualquier partida puntuada; esto no dice nada de cómo juega. La tanda completa salió por 143,82 \$ a precios de lista, también un mínimo, todo con mi suscripción.

## A medias: la regla que las pruebas no ven

**Un world model puede pasar todas las comprobaciones y aun así perder, cuando una regla que casi nunca sale en las pruebas decide las partidas que importan.** De eso iba [mi paper del verano](/es/blog/verified-world-model-still-loses) ([arXiv:2607.14169](https://arxiv.org/abs/2607.14169)). Tomé un pequeño juego tipo ajedrez del paper de DeepMind y le añadí una regla: si una partida larga llega al límite de jugadas con los dos generales vivos, gana el bando con más material. El juego aleatorio casi nunca llega ahí; el juego bueno llega más o menos la mitad de las veces.

Primero construí a mano un modelo sin esa regla: reproducía perfectamente sus partidas de muestra, acertaba al menos el 98 % de las posiciones que visita el planificador y aun así perdía de forma sistemática, con una tasa de victorias de 0,404 frente a 0,495 con las reglas correctas. Un modelo escrito por el propio proceso de síntesis, sin la misma regla, salió peor: 0,345. Sigue siendo barato por partida, pero peor por victoria, y ninguna comprobación habitual te avisa.

## No: una tarea real de planificación de Terminal-Bench

**En una tarea real de Terminal-Bench no conseguí darle al modelo pequeño un world model que funcionara, así que la pregunta del coste ni se planteó.** [Terminal-Bench](https://www.tbench.ai/) es el benchmark de tareas largas de línea de comandos del artículo anterior. Elegí production-planning: planificar cinco días de pedidos de una fábrica contra máquinas, stock y caducidades. En el leaderboard público, Opus 5.5 la pasó 5 de 5 veces, a 7,31 \$ por intento; Haiku y Sonnet, 2 de 5.

- **El modelo de Haiku pasó sus pruebas y no encontró ningún plan.** Haiku escribió un modelo de la planta para que un algoritmo de búsqueda planificara con él. Pasó 14 de 14 y 13 de 14 comprobaciones que yo había escrito a partir de las instrucciones públicas, pero con los datos reales la búsqueda solo colocó entre 5 y 8 de los 10 pedidos necesarios.
- **Lo decidieron dos reglas que las instrucciones dejan abiertas:** si un pedido tarda lo de su primera operación o lo de todas, y si un grupo de piezas sustitutas se comparte en toda la fábrica o dentro de un producto. Haiku se equivocó en las dos. Las respuestas solo están en el código del corrector. Incluso con las dos corregidas, solo para diagnosticar, la búsqueda de Haiku no encontró el plan de 10 pedidos.
- **Un modelo aprendido también falló.** En otra tarea, ajusté un modelo abierto pequeño (Qwen2.5, 0,5 mil millones de parámetros) para predecir qué imprimiría la terminal. Suspendió el examen que había fijado de antemano, con 5 de 9 comprobaciones: entre otras cosas, predijo éxito en el 83 % de los comandos que en realidad habían fallado.

Esto no demuestra que los world models no puedan abaratar a Haiku en tareas de terminal. Demuestra que yo no conseguí construir uno correcto, con unos pocos dólares de llamadas a Haiku y unas nueve horas en las GPU gratuitas de Kaggle, y que lo que se interpuso fue el propio mundo: reglas que no están del todo escritas y resultados difíciles de predecir.

## Qué lo decide

**Si las reglas se pueden escribir completas, y si los casos que importan aparecen cuando las compruebas.**

| Caso | Reglas | Resultado |
|---|---|---|
| Conecta 4 | Completas y cortas | Una copia exacta del juego, miles de veces más barata por victoria |
| La regla rara | Falta una regla decisiva | Pasa todas las pruebas y pierde: barato, con peores resultados |
| Terminal-Bench | Dos reglas ambiguas | La lectura equivocada, sin plan: no hubo comparación de coste posible |

Hay dos cosas más que mueven la frontera. **La reutilización:** aquí las reglas costaron un tercio de céntimo y se pagaron en la primera partida; un modelo que cuesta horas escribir necesita muchas decisiones para amortizarse. **Comprobarlo donde se usa:** Conecta 4 se podía comprobar en las posiciones que visita un planificador fuerte, mientras que la regla rara se escondía porque las comprobaciones salían de partidas aleatorias.

## Qué me llevo

- **Antes de pagar a un modelo por cada paso de una decisión repetitiva, pregúntate si esa decisión tiene reglas que podrías escribir.** Si las tiene, un modelo pequeño que las escriba una vez más una búsqueda normal pueden salir miles de veces más baratos, y jugar igual de bien.
- **Prueba el world model donde llegan las buenas decisiones, no en situaciones aleatorias.** Ahí es donde se esconde una regla que falta.
- **Aclara las reglas ambiguas en la especificación antes de que el modelo pequeño elija una lectura por ti.**
- **Mira el esfuerzo y la tasa de victorias junto al precio.** Lo más barato por victoria y lo que más gana son preguntas distintas.

Junto al artículo anterior, la lección es la misma vista desde los dos lados: la lista de precios no decide la factura. El modelo grande gana cuando gasta muchos menos tokens; el pequeño gana cuando puede convertir el problema en código que escribe una vez.

---

*Código, documento de diseño y resultados completos: [code-world-models, rama exp/claude-cost-per-win](https://github.com/JaviMaligno/code-world-models/tree/exp/claude-cost-per-win). Paper: «When a Verified World Model Still Loses» ([arXiv:2607.14169](https://arxiv.org/abs/2607.14169)). Artículo anterior: [El modelo grande puede ser el barato](/es/blog/the-bigger-model-can-be-cheaper).*
