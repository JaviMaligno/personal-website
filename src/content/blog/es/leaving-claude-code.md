---
title: "Dejar Claude Code: qué se muda y qué se pierde"
description: "¿Qué perderías si dejaras Claude por ChatGPT o Gemini? Probé el importador oficial de Codex con una copia de mi propia configuración para ver qué se lleva. Los ficheros se mudaron. Algunos de los límites que había puesto, no."
pubDate: 2027-01-04
tags: ["IA", "Anthropic", "OpenAI", "Gemini", "Agentes"]
lang: es
translationKey: leaving-claude-code
heroImage: "/blog/leaving-claude-code.png"
---

¿Qué perdería si dejara Claude por ChatGPT o Gemini? No sería una mudanza pequeña: Claude Code ha sido mi herramienta favorita durante mucho tiempo, y buena parte de mi forma de trabajar vive dentro.

Hace unas semanas escribí sobre [un modelo de Claude que se negó a hacer mi trabajo](/es/blog/what-good-is-a-model-you-cant-use), y acabé recomendando no atar una línea de trabajo a un solo proveedor. Esta era una forma de descubrir cuánto me había atado yo.

## Por qué ahora

**El motivo para irse es la confianza.** En diciembre, unos investigadores descubrieron que la aplicación de escritorio de Claude llevaba [un módulo cifrado que Anthropic podía activar desde sus servidores](https://github.com/LiteLoaderCC/claude-risk-control-report) para inspeccionar el ordenador en el que estaba. No he encontrado ningún aviso previo a los usuarios.

[Anthropic reconoce la prueba](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude). Dice que buscaba fraude, que duró del 15 al 27 de diciembre en menos del 10 % de las cuentas personales, y que recogió identificadores del dispositivo, datos del hardware, ajustes de seguridad y de red, y si había ciertas herramientas instaladas. Dice que no leyó chats, documentos ni nada que se escribiera, que al actualizar la aplicación el código desaparece y que está borrando los datos, salvo los que la ley le obligue a guardar. También reconoce que sus aplicaciones de móvil llevaban código de una prueba parecida, y que el código «era más amplio de lo que la prueba necesitaba, y podría haber permitido acceder a datos que no recogimos».

Los investigadores vieron que el módulo también podía contar pulsaciones de teclado y movimientos del ratón durante cinco segundos, aunque no qué teclas, y listar los puertos abiertos. [The Next Web señaló](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic) que ese recuento no aparece en la lista de Anthropic. Lo que el código podía pedir está documentado. Lo que envió desde cada ordenador no, porque el informe iba cifrado.

Anthropic dice que la comprobación nunca se ejecutó en los planes Team ni Enterprise. No tengo forma de verificarlo, y según ella misma un plan personal en un ordenador del trabajo sí podía entrar. Así que para mí no zanja el asunto. Cualquier empresa tiene que poder fiarse de lo que un proveedor instala en sus máquinas. Este instaló algo, no lo dijo y lo explicó cuando lo pillaron.

**Quitar ese módulo no quitó todas las comprobaciones.** La aplicación también carga un script de Sift, una empresa externa de detección de fraude, desde una dirección que parece de la propia Anthropic. Entre los datos enviados desde el ordenador de David Bellamy apareció [el título de un chat privado sobre una duda de salud](https://github.com/DavidBellamy/claude-sift-beacon-evidence). Miré los ficheros que la aplicación había dejado en mi Mac y encontré cuatro de esos envíos, del 11 y el 14 de diciembre. Cada uno llevaba 78 campos: el identificador de mi cuenta, el título y la dirección de la página, y datos de la pantalla, el procesador, los gráficos y el audio que ayudan a reconocer el ordenador. Los cuatro títulos eran genéricos, no de mis chats. Con esos ficheros no puedo saber si se enviaron otros. Anthropic sí [incluye a Sift en su lista de proveedores](https://trust.anthropic.com/subprocessors) para detectar fraude y abusos. Después [ha reconocido](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider) que le envió los títulos de chats, proyectos y artefactos desde junio de 2024 hasta diciembre de 2026, en todos los planes, y en algunos casos la ubicación del móvil. Dice que no fue intencionado, que no se compartieron conversaciones completas, aunque un título puede citar literalmente lo que escribió el usuario, y que Sift está colaborando para borrar los datos. Esa página no menciona el identificador de la cuenta ni los datos que ayudan a reconocer el ordenador, que sí estaban en los cuatro envíos de mi Mac.

Hay una segunda acusación, más débil. Tres investigadores han señalado coincidencias entre su trabajo sin publicar y cosas que Anthropic hizo después. [Uno de ellos dice que no puede demostrar la relación](https://traictory.com/news/2026-12-30-anthropic-research-copying-accusations), y Anthropic niega los otros dos casos. OpenAI recibió una queja parecida en septiembre. Yo no cambiaría de proveedor solo por eso.

## Los modelos ya permiten irse

**Hace un año habría dicho que cambiar de proveedor era aceptar un modelo claramente peor. Hoy no lo diría.** Estas son las notas del [índice de Artificial Analysis](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1), que resume muchas pruebas en un número, cada modelo con el nivel de esfuerzo indicado, y [lo que cuesta cada tarea del índice](https://artificialanalysis.ai/embed/llm-performance-leaderboard):

| Modelo | Nota | Coste por tarea |
|---|---|---|
| Claude Opus 5.6 (max) | [65](https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6) | 11,54 \$ |
| Claude Opus 5.6 (xhigh) | 62 | 3,48 \$ |
| OpenAI GPT-6.3 Astra (max) | 61 | 9,33 \$ |
| Google Gemini 4 Neon (xhigh) | 59 | 10,79 \$ |
| Google Gemini 4 Carbon (high) | 55 | – |

Opus va por delante, así que dejarlo tiene un coste. Al máximo es también el más caro de los que tienen coste publicado, pero un nivel por debajo sigue sacando algo más de nota que los demás por alrededor de un tercio de lo que cuestan.

Pero unos puntos en un índice no te dicen cómo es trabajar con un modelo. Cuando Cognition pasó sesiones reales de su agente de programación del Opus anterior a Neon, [el código se aceptó en la misma proporción y hubo menos quejas de que el agente se hubiera extralimitado](/es/blog/same-score-different-coworker). En mi trabajo ya uso Astra cada vez más. Y cuando di [diecinueve tareas mías a siete modelos](/es/blog/the-task-not-the-model), qué tarea era explicó al menos diez veces más de la diferencia en correcciones que qué modelo la hacía. Ninguno de los modelos de esta tabla estaba en esa prueba, así que me tocará repetirla.

## La herramienta que rodea al modelo

**Lo que voy a echar de menos es Claude Code, más que Claude.** El programa que rodea al modelo, el harness, decide qué ve el agente, qué puede tocar y qué hace cuando se atasca. Para mí, el de Claude Code sigue siendo el más cómodo de usar, sobre todo para configurarlo y para manejar subagentes, los ayudantes a los que reparte partes de un trabajo.

El harness también cambia los resultados. En [un estudio](https://arxiv.org/abs/2608.26218) con el mismo modelo y las mismas 169 tareas, con poco espacio para el contexto, cambiar solo el harness subió las resueltas de 43 a 72. Pero no hay un ganador para todo. [Harness-Bench](https://arxiv.org/abs/2605.27922) comparó siete harness con diez modelos, y ninguno fue el mejor con los diez. Claude Code quedó primero con uno y último con otro, Kimi-K3, donde ganó OpenCode, que es abierto. Cada combinación se probó una sola vez y no había modelos de Claude, así que no sacaría conclusiones de las diferencias pequeñas.

Alternativas hay muchas. OpenAI tiene Codex, que ya uso a diario. Google tiene Antigravity. Entre las abiertas están [OpenCode](https://github.com/anomalyco/opencode), [OpenHands](https://github.com/OpenHands/OpenHands), [Goose](https://github.com/aaif-goose/goose) y [Cline](https://github.com/cline/cline).

Por la vía abierta, yo elegiría tarea a tarea. Los mejores modelos abiertos siguen por detrás de los mejores cerrados en conjunto. En mis diecinueve tareas, sin embargo, tres de los cuatro abiertos quedaron en la misma franja que Opus 5, y solo DeepSeek quedó claramente por detrás. Todos corrían dentro de Claude Code, así que eso dice algo de los modelos y nada de los harness abiertos, que no he medido. Para trabajo acotado y fácil de comprobar, los consideraría ya.

Hay dos cosas que pesan más que las notas. **La primera es el precio.** Con el uso que yo les doy, pagar los mejores modelos por token sale muchísimo más caro que una suscripción, y no todas las suscripciones sirven fuera de su propia herramienta. Anthropic [no permite que otras herramientas usen sus planes personales en tu nombre](https://code.claude.com/docs/en/legal-and-compliance). OpenAI [sí deja usar tu plan de ChatGPT](https://learn.chatgpt.com/docs/sign-in-with-chatgpt) en algunas, entre ellas OpenCode. **La segunda es qué te dejan usar.** En un sector muy regulado no todos los modelos son aceptables, por buena nota que saquen: importa quién lo hace, dónde se ejecuta y qué pasa con los datos.

## Probé el importador con mi configuración

**OpenAI y Google tienen ya un importador oficial para quien viene de Claude Code.** En Codex se escribe `/import`, o se abre Settings → Import en la aplicación de escritorio de ChatGPT. En Antigravity es `/migrate-agent-settings` en la aplicación de escritorio, más `agy plugin import claude` en la terminal para los plugins.

Probé el de Codex, versión 0.180.0. Primero le dejé mirar mi configuración real sin cambiar nada. Después lancé la importación sobre una copia sin credenciales, y comparé los dos lados fichero a fichero. Añadí dos comandos y una regla que prohíbe leer un fichero de contraseñas, porque no tenía ninguno propio con el que probar.

| Lo que tenía | Qué pasó |
|---|---|
| Instrucciones (`CLAUDE.md`) | Copiadas a `AGENTS.md`, con algunos cambios en el texto |
| 18 skills propios | Copiados todos, con algunos cambios en el texto |
| Hooks, los scripts que se ejecutan antes o después de una acción | Copiados. Codex pide revisarlos antes de que se ejecuten |
| Servidor MCP, la conexión con otra herramienta | Copiado, incluidas las variables donde va su contraseña |
| 2 subagentes | Copiados, pero sin la lista de herramientas que puede usar cada uno |
| Comandos | El sencillo se convirtió en skill. El que recibe un argumento se quedó fuera |
| Regla que prohíbe leer un fichero de contraseñas | No se copió |
| Plugins, paquetes de skills y herramientas | Llegaron 13 de 15 |
| Notas que Claude guarda de cada proyecto | Encontró las de 11 de 29 proyectos |
| Conversaciones recientes | Encontró 41 |

*En las dos últimas filas, la cifra es lo que encontró en mi configuración real. Para ver cómo llegan, importé una copia de un proyecto: sus 103 notas llegaron idénticas, y tres conversaciones conservaron todos los mensajes, con las acciones del agente convertidas en texto. Lancé la importación desde la interfaz de programación de Codex, no escribiendo `/import`. Tardó tres minutos.*

Copiar todo eso a mano me habría llevado una tarde. Los problemas están en lo que no se ve a primera vista:

- **Pierde límites.** Uno de mis subagentes comprueba guiones y tenía una lista de herramientas que solo le dejaba leer ficheros. A Codex llegó con las mismas instrucciones y sin esa lista. La regla del fichero de contraseñas desapareció. Nada en los ficheros que creó dice que falte algo. [La página de OpenAI](https://learn.chatgpt.com/docs/import) sí avisa de que revises los permisos, así que léela antes.
- **Cambia la palabra «Claude» por «Codex», también donde no debe.** Uno de mis skills ejecuta un script guardado en su propia carpeta. El importador reescribió la ruta como `~/.Codex/skills/…` y puso el skill en otro sitio, así que la ruta no lleva a ninguna parte.
- **Se deja notas.** Solo encontró las de proyectos que conservan alguna conversación en el disco. El proyecto con más notas, 320 ficheros, sí tiene conversaciones y tampoco aparecía. No sé por qué.

De Google probé el importador de plugins, que trajo 13 de 15. Dio por instalado un subagente que el propio comprobador de Google rechaza después, porque pide un modelo de Claude. No pude probar `/migrate-agent-settings`: está documentado para la aplicación de escritorio, y la versión de terminal que usé, la 1.6.7, no lo reconoce. Cuando se lo pedí allí de todos modos, el agente migró la carpeta del proyecto por su cuenta: las instrucciones, dos skills y los dos comandos, incluido el que Codex había dejado fuera. [La documentación del comando oficial](https://antigravity.google/docs/migration/claude-code/) dice con claridad lo que deja fuera: los hooks y permisos de tus ajustes, las notas automáticas de Claude y el `CLAUDE.md` de cada proyecto, que hay que renombrar a `AGENTS.md`. Sí dice que traduce las herramientas que puede usar cada subagente, que es donde me falló Codex.

## Lo que hay que mudar a mano

**Ninguno de esos dos importadores se lleva lo que un equipo tiene en la nube de Claude.** Gemini puede [importar chats de Claude](https://support.google.com/gemini/answer/16868299), pero solo entre cuentas personales y no en el Espacio Económico Europeo, Suiza ni el Reino Unido. Para lo demás hay equivalentes, no copias:

| En Claude | En ChatGPT / Codex | En Google |
|---|---|---|
| Rutinas programadas | [Tareas programadas](https://learn.chatgpt.com/docs/automations), o un [dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot), un asistente con su propio ordenador en la nube | Automatizaciones de Antigravity |
| Artefactos | [Sites](https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites), partiendo del HTML | Gemini Canvas |
| Proyectos | Proyectos de ChatGPT | Cuadernos de Gemini |
| `claude -p`, para lanzarlo desde un script | `codex exec` | `agy -p` |

Si tienes que hacerlo con un equipo, este es el orden que yo seguiría:

1. **Haz la lista de lo que solo existe en Claude.** Notas, ajustes personales, rutinas, artefactos. Lo que está en el repositorio ya está a salvo.
2. **Pasa el conocimiento al repositorio.** Un `AGENTS.md` y una carpeta de skills los puede leer más de una herramienta. Mis instrucciones globales ya son un solo fichero que Claude Code y Codex comparten con un enlace.
3. **Lanza el importador y compara.** No te fíes de la lista que enseña al final.
4. **Prueba primero las prohibiciones.** Pídele al agente lo que no debe hacer y mira si se para.
5. **Apaga la herramienta vieja al final,** y cambia las contraseñas que tenía.

Si vas a convivir con dos herramientas, [RuleSync](https://github.com/dyoshikawa/rulesync) genera la configuración de cada una desde una sola fuente. Lo probé con la misma copia, para Codex y Antigravity. Conservó en las dos la regla del fichero de contraseñas, y también el comando que recibe un argumento. Perdió igualmente la lista de herramientas de cada subagente, y no toca ni las notas ni las conversaciones.

## No cambiar una dependencia por otra

**La clave no es acertar con el proveedor, sino poder cambiar sin que duela.** OpenAI y Google podrían hacer lo mismo mañana. No he examinado sus aplicaciones como esos investigadores examinaron la de Claude. También recogen datos de uso, y sus condiciones también pueden cambiar.

Eso pide una estructura y un plan antes de necesitarlos:

- **Lo que sé vive en mis ficheros.** Instrucciones, skills y notas, en texto y en un repositorio. La mitad la tenía hecha sin haberlo planeado: los skills y las instrucciones se mudaron porque eran texto. Lo que me dio problemas fue lo que solo entiende una herramienta: sus permisos, sus comandos y sus notas.
- **Los límites están escritos y se prueban en cada herramienta.** En mi prueba desaparecieron algunos, y nada en los ficheros importados lo decía.
- **Dos proveedores en uso a la vez.** No uno en uso y otro en un cajón: los dos con trabajo real cada semana. Así sabes qué hace bien cada uno y, si uno te falla, cambiar es usar más el otro.

Claude Code sigue siendo la que más me gusta. Es una buena razón para seguir usándola, y una mala para depender de ella.

---

*He escrito esto con Claude, que es de Anthropic, la empresa a la que critico. Por eso Codex, el agente de OpenAI, investigó los hechos por separado y revisó el borrador en busca de favoritismo. Codex también es parte interesada: es una de las herramientas que ganan si dejas Claude.*
