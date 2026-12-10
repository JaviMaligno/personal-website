---
title: "A veces el modelo pequeño sale más barato, y qué lo decide"
description: "Le di al modelo pequeño un modelo de su mundo. En Conecta 4, Claude Haiku escribiendo las reglas como código y dejando jugar a un algoritmo de búsqueda salió miles de veces más barato por victoria que Sonnet y Opus; con una regla rara ausente, un modelo que pasaba todas las pruebas seguía perdiendo; en una tarea real de Terminal-Bench no conseguí construir uno que funcionara. Lo que decide es si las reglas se pueden escribir."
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

En [el artículo anterior](/es/blog/the-bigger-model-can-be-cheaper), el modelo grande y más caro a veces salía más barato por tarea terminada, porque gastaba muchos menos tokens para llegar. Terminaba con otra forma de darle la vuelta a la factura, desde el lado del modelo pequeño: darle un modelo de su entorno, para que pueda resolver el problema con código normal en lugar de pagar un modelo en cada paso.

Lo probé en tres sitios. La primera vez funcionó de forma espectacular, la segunda el modelo pasó todas las comprobaciones y aun así perdió, y la tercera no conseguí un modelo utilizable. Así que la respuesta honesta es «a veces sí, a veces no», y lo interesante es qué decide cuál de las dos te toca.

## La idea: escribir el mundo una vez y dejar que juegue la búsqueda

**Un code world model son las reglas de un entorno escritas como programa, para que un planificador clásico pueda mirar hacia delante sin llamar a un modelo de lenguaje.** La idea viene de [Code World Models for General Game Playing](https://arxiv.org/abs/2510.04542), de DeepMind: en vez de pedirle a un modelo que elija cada jugada, le pides una vez que escriba el juego en Python (jugadas legales, qué hace cada una, quién ha ganado) y le pasas ese programa a [Monte Carlo Tree Search](https://es.wikipedia.org/wiki/B%C3%BAsqueda_de_%C3%A1rbol_Monte_Carlo) (MCTS), un algoritmo de búsqueda que juega muchas continuaciones posibles y elige la jugada que mejor sale. Pasé parte del verano con este paradigma y escribí [un paper sobre dónde se rompe](/es/blog/verified-world-model-still-loses).

El argumento de coste es sencillo. Un modelo que juega directamente paga una llamada en cada jugada de cada partida. Un modelo que escribe el world model paga una vez; después, cada partida es CPU. Si el programa es correcto, el modelo pequeño solo tiene que traducir bien reglas a código, que es mucho más fácil que jugar bien.

## Sí: Conecta 4, a precios de lista de la API

**En Conecta 4, Haiku escribiendo las reglas una vez y MCTS jugando con ellas costó una fracción de céntimo por victoria; Sonnet y Opus eligiendo cada jugada costaron 58 y 75 céntimos.** Lo monté para que la comparación pudiera salir mal:

- **El brazo del world model.** Claude Haiku 5.5, el modelo más pequeño actual de Anthropic, con su esfuerzo por defecto (medium), escribe Conecta 4 en Python a partir del texto de las reglas y lo corrige hasta que reproduce sus propias partidas de muestra. Construí cinco versiones independientes y comprobé cada una contra el juego real en 3.300 posiciones que no había visto, incluidas las que visita un planificador fuerte. Las cinco pasaron al primer intento. Después MCTS con 400 simulaciones por jugada juega sobre ellas.
- **Los brazos directos.** Sonnet 5.5 con esfuerzo high y Opus 5.5 con medium eligen ellos cada jugada. Reciben las reglas completas, un tablero etiquetado, la lista de jugadas legales y un reintento pagado si responden con una jugada ilegal. Elegí el esfuerzo de cada modelo antes de las partidas reales, con doce problemas reservados y una regla escrita de antemano.
- **El rival.** MCTS con 200 simulaciones sobre las reglas verdaderas, elegido en un piloto para que ni los jugadores directos ni el planificador quedaran en el 0 % o el 100 %.
- **La factura.** 100 partidas por brazo, en 50 parejas con los asientos cambiados. Todas las llamadas pasaron por Claude Code con mi suscripción, y valoré los tokens que reportaba a precios de lista de la API de Anthropic, llamadas fallidas incluidas. El coste único del world model, unos 0,003 \$ por versión, se reparte entre 30 partidas por versión.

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
<figcaption>Arriba y a la izquierda es mejor. El brazo del world model sale más de 3.000 veces más barato por victoria que Sonnet y Opus, y gana más partidas que los dos. Haiku con esfuerzo max jugando directo gana casi todas, a un precio por victoria del mismo orden que los modelos grandes.</figcaption>
</figure>

| Conecta 4, 100 partidas vs MCTS-200 | Victorias / empates / derrotas | Gasto en jugar | Coste por victoria |
|---|---:|---:|---:|
| Haiku escribe las reglas, juega MCTS | 63 / 3 / 34 | 0 \$ (CPU) | 0,00016 \$ |
| Sonnet 5.5 high, directo | 39 / 3 / 58 | 22,49 \$ | 0,58 \$ |
| Opus 5.5 medium, directo | 44 / 0 / 56 | 33,08 \$ | 0,75 \$ |
| Haiku 5.5 medium, directo | 23 / 1 / 76 | 0,82 \$ | 0,036 \$ |
| Haiku 5.5 max, directo | 98 / 0 / 2 | 37,89 \$ o más | 0,39 \$ o más |

**El resultado pasó todas las comprobaciones que había fijado antes de las partidas.** El intervalo pareado al 95 % de cuánto más paga Sonnet por victoria va de 0,40 \$ a 0,94 \$, y el de Opus de 0,58 \$ a 0,99 \$; los dos siguen muy por encima de cero si quito cualquiera de las cinco versiones del world model, y si cuento toda partida rejugada en contra del lado más barato. El world model seguiría saliendo más barato aunque se usara para una sola partida: los 0,003 \$ de una versión repartidos sobre sus resultados siguen dando medio céntimo por victoria. Cuando el jugador con world model se enfrentó directamente a Sonnet y a Opus, ganó a Opus 17–12 (un empate) y a Sonnet 23–7, en 30 partidas cada uno.

**El programa de Haiku jugó exactamente como el juego real.** MCTS con las mismas 400 simulaciones sobre las reglas verdaderas, que corrí como control, sacó las mismas 63 victorias, 3 empates y 34 derrotas, partida por partida. Toda la fuerza viene de la búsqueda; Haiku solo tenía que traducir bien las reglas, y lo hizo, cinco veces de cinco. En el tres en raya, la comprobación secundaria, el mismo brazo volvió a ser el más barato por victoria frente a todos los jugadores directos, con la mayoría de partidas en empate.

## La objeción: Haiku con esfuerzo max lo gana casi todo

**Haiku 5.5 con esfuerzo max, eligiendo él cada jugada, ganó 98 de 100 partidas, pero cada victoria costó al menos 0,39 \$, unas 2.400 veces lo del world model.** Es el jugador más fuerte de la tabla y el caso más claro del aviso [del artículo anterior](/es/blog/the-bigger-model-can-be-cheaper): el esfuerzo es parte del precio. Con esfuerzo medium, el mismo modelo ganó 23. Si necesitas ganar lo máximo posible y el coste no importa, es la respuesta; si necesitas victorias baratas, no lo es.

Su fila también arrastra los problemas prácticos de la tanda, que cuento tal como pasaron:

- **Algunas de sus jugadas tardaron más que cualquier límite que había previsto.** Haiku con esfuerzo max puede pensar cientos de miles de tokens en una sola jugada de Conecta 4. Había puesto un tope de 1.800 segundos por llamada y de 2.700 por jugada contando reintentos. La partida 25 de una tanda se reinició 14 veces sin terminar. El 9 de diciembre, antes de las 15 últimas partidas de esa tanda, subí los límites a 5.400 y 8.100 segundos solo para ellas, y dejé el cambio fechado en el documento de diseño. Cambiaron los dos límites a la vez, así que no puedo decir cuál permitió acabar esas partidas. Después del cambio, dos llamadas que salieron bien tardaron unos 2.100 segundos cada una; con el tope original habrían dado timeout.
- **Los dos límites dieron resultados parecidos.** Con los límites originales: 84 victorias, 1 derrota, 0,37 \$ por victoria, contando los 3,49 \$ gastados en los intentos fallidos de la partida 25. Con los largos: 14 victorias, 1 derrota, 0,50 \$ por victoria. Dejando fuera esas 15 partidas: 0,33 \$ por victoria.
- **Su comparación con el world model queda sin concluir por mis propias reglas.** 27 de sus 100 partidas hubo que rejugarlas tras un timeout, un corte de cuota, una caída de red o una ejecución interrumpida, y yo había fijado de antemano que más de un 5 % de rejugadas deja la comparación sin concluir. Su coste es además una cota inferior: 50 de sus llamadas, la mayoría timeouts, no tienen coste registrado. El intervalo del world model frente a él queda lejos de cero, pero me quedo con el veredicto que dan las reglas.

**Sonnet con esfuerzo max no se jugó.** Pasó el piloto de esfuerzo, resolviendo los doce problemas frente a los once de Sonnet high, pero se habría llevado cerca del 80 % del presupuesto, unos 770 \$ en vez de 149 \$ a precios de lista. Lo quité por coste antes de cualquier partida puntuada, así que esto no dice nada de cómo juega Sonnet max. La tanda completa salió por 143,82 \$ a precios de lista, una cota inferior por lo mismo de antes, todo con mi suscripción.

## A medias: la regla que las pruebas no ven

**Un world model puede pasar todas las comprobaciones y aun así perder, cuando una regla que casi nunca aparece en las pruebas decide las partidas que importan.** De eso iba [mi paper del verano](/es/blog/verified-world-model-still-loses) ([arXiv:2607.14169](https://arxiv.org/abs/2607.14169)), y es el caso intermedio aquí. Tomé un pequeño juego tipo ajedrez del paper de DeepMind y le añadí una regla: si una partida larga llega al límite de jugadas con los dos generales vivos, gana el bando con más material. El juego aleatorio casi nunca llega ahí; el juego bueno llega más o menos la mitad de las veces.

Sin esa regla en el texto, salió un world model que reproducía perfectamente sus partidas de muestra y acertaba al menos el 98 % de las posiciones que visita el planificador, y que aun así perdía de forma sistemática: una tasa de victorias de 0,404 frente a 0,495 con las reglas correctas. El lado del coste no cambia, una síntesis barata y juego gratis, pero lo que compras es un jugador que se equivoca justo donde cuenta. Barato por partida, peor por victoria, y nada en las comprobaciones habituales te avisa.

## No: una tarea real de planificación de Terminal-Bench

**En una tarea real de Terminal-Bench no conseguí darle al modelo pequeño un world model que funcionara, así que la pregunta del coste ni siquiera llegó a plantearse.** [Terminal-Bench](https://www.tbench.ai/) es el benchmark de tareas largas de línea de comandos del artículo anterior. Elegí production-planning, en la que el agente tiene que planificar cinco días de pedidos de una fábrica contra máquinas, stock y caducidades. Parecía hecha para esto: un problema de planificación con un objetivo. En el leaderboard público, Opus 5.5 la pasó 5 de 5 veces a 7,31 \$ por intento, frente a 2 de 5 tanto de Haiku como de Sonnet.

- **El modelo ejecutable de Haiku pasó sus propias pruebas y no encontró ningún plan válido.** Haiku leyó los datos de la tarea y escribió un modelo de la planta (pedidos, líneas, lotes, cambios de formato) para que un algoritmo de búsqueda planificara con él. Pasó 14 de 14 y 13 de 14 comprobaciones sintéticas que yo había escrito a partir de las instrucciones públicas. Con los datos reales, la búsqueda llegó a colocar entre 5 y 8 de los 10 pedidos que pide la tarea, así que no envió nada.
- **Lo decidieron dos reglas, y las instrucciones dejan las dos abiertas.** Si un pedido tarda lo de su primera operación o lo de todas, y si un grupo de piezas sustitutas se comparte en toda la fábrica o solo dentro de un producto. Haiku eligió la lectura equivocada de las dos. Las respuestas están en el código del corrector, así que escribirlas en las instrucciones habría sido ajustar la tarea al examen. Con las dos corregidas en memoria, solo para diagnosticar, el plan de 10 pedidos existe, y la búsqueda de Haiku seguía sin encontrarlo: su estimación de qué planes parciales prometían la llevaba por el camino equivocado.
- **Un world model aprendido también falló.** En otra tarea, que Opus y Sonnet pasaron siempre en el leaderboard y Haiku nunca, ajusté un modelo abierto pequeño (Qwen2.5 de 0,5 mil millones de parámetros) para que predijera qué imprimiría la terminal ante un comando propuesto. Antes de usarlo con Haiku había fijado un examen de fidelidad. Pasó 5 de 9 comprobaciones: ordenó bien solo el 53 % de los pares de comandos frente al 70 % exigido, y predijo éxito en el 83 % de los comandos que en realidad habían fallado. Paré ahí, como decía el examen.

Esto no demuestra que los world models no puedan abaratar a Haiku en tareas de terminal. Demuestra que yo no conseguí construir uno correcto, con unos pocos dólares de llamadas a Haiku y unas nueve horas en las GPU gratuitas de Kaggle, y que lo que se interpuso fue el propio mundo: reglas que no están del todo escritas y resultados difíciles de predecir.

## Qué lo decide

**Lo que decide es si las reglas se pueden escribir completas, y si los casos que importan aparecen cuando las compruebas.**

| Caso | Reglas | Qué construyó el modelo pequeño | Coste por acierto |
|---|---|---|---|
| Conecta 4 | Completas, cortas, en el prompt | Una copia exacta del juego | Miles de veces menor |
| La regla rara | Falta en el texto una regla decisiva | Un modelo que pasa todas las pruebas y pierde | Barato, pero con peores resultados |
| Planificación de Terminal-Bench | Dos reglas ambiguas en las instrucciones | Un modelo con la lectura equivocada | No hubo comparación posible |

Hay dos cosas más que mueven la frontera:

- **Cuántas veces lo reutilizas.** Aquí el modelo costó un tercio de céntimo y se pagó en la primera partida. Un world model que a un modelo grande le cuesta horas escribir necesita muchas decisiones para amortizarse.
- **Si puedes comprobarlo donde se va a usar.** Conecta 4 se podía comprobar en las posiciones que visita un planificador fuerte. La regla rara se escondía porque las comprobaciones salían de partidas aleatorias. La terminal no tenía ninguna forma barata de comprobarse.

## Qué me llevo

- **Antes de pagar a un modelo por cada paso de una decisión repetitiva, pregúntate si esa decisión tiene reglas que podrías escribir.** Si las tiene, un modelo pequeño que las escriba una vez y código normal que haga la búsqueda pueden salir miles de veces más baratos, y jugar igual de bien.
- **Prueba el world model en las situaciones a las que llegan las buenas decisiones, no en situaciones aleatorias.** Ahí es donde se esconde una regla que falta.
- **Si las reglas son ambiguas en la especificación, el modelo pequeño elegirá una lectura y no sabrás cuál hasta que falle.** Aclara antes la ambigüedad en la especificación, con información que tendrías en producción, no con la del corrector.
- **Mira el esfuerzo y la tasa de victorias junto al precio.** El mismo modelo pequeño con esfuerzo max fue el mejor jugador y el caro. Lo más barato por victoria y lo que más gana son preguntas distintas.

Junto con el artículo anterior, la imagen es la misma vista desde los dos lados: la lista de precios no decide la factura. El modelo grande gana cuando gasta muchos menos tokens; el pequeño gana cuando puede convertir el problema en código que solo tiene que escribir una vez.

---

*Código, documento de diseño y resultados completos: [code-world-models, rama exp/claude-cost-per-win](https://github.com/JaviMaligno/code-world-models/tree/exp/claude-cost-per-win). Paper: «When a Verified World Model Still Loses» ([arXiv:2607.14169](https://arxiv.org/abs/2607.14169)). Artículo anterior: [El modelo grande puede ser el barato](/es/blog/the-bigger-model-can-be-cheaper).*
