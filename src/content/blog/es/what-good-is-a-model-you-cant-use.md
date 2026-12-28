---
title: "¿De qué sirve un modelo tan bueno si no lo puedes usar?"
description: "Claude Opus 5.6 se negó a seguir con mi experimento de modelos de lenguaje diminutos porque podría acelerar la IA de frontera. La norma que me paró no se aplica a la empresa que la escribió. He escrito esto con el modelo que me bloqueó, y lo he pillado siendo blando con su creador."
pubDate: 2026-12-24
tags: ["IA", "Anthropic", "Claude", "Seguridad", "Investigación"]
lang: es
translationKey: what-good-is-a-model-you-cant-use
heroImage: "/blog/what-good-is-a-model-you-cant-use.png"
---

El 21 de diciembre Anthropic publicó Claude Opus 5.6, su nuevo modelo Opus más capaz. Me cambié a él en mitad de un experimento, reinicié la sesión y escribí «ya he reiniciado». Ese era el mensaje entero.

Lo paró. Lo intenté otra vez y lo volvió a parar. A la mañana siguiente mandé las mismas palabras por tercera vez y me salió esto:

![Aviso de Claude Code: las protecciones de Opus 5.6 han marcado esta sesión. Responde Opus 5.5 en su lugar. Detalles: frontier_llm](/blog/what-good-is-a-model-you-cant-use-notice.png)

La categoría era `frontier_llm`. La explicación que quedó en el registro de mi sesión dice que la petición puede implicar trabajo que acelere el desarrollo de la IA de frontera.

## Qué estaba haciendo

**Estaba entrenando modelos de juguete para responder a una pregunta sobre la inteligencia, no compitiendo con nadie.** La pregunta es cuánto de lo que parece inteligencia en un modelo de lenguaje viene del modelo y cuánto de los datos con los que se entrenó. Para probarlo entreno transformers muy pequeños, de cuatro u ocho capas, con mundos inventados en los que controlo cada hecho que ven. Corren en las GPU gratuitas de Kaggle, con una cuota semanal.

De ahí no va a salir un rival de Claude. Mi mensaje tampoco era el problema: la sesión llevaba las notas del experimento, y lo más probable es que saltara por ellas.

## No fue solo una falsa alarma

**Mi primera reacción fue pensar que el filtro se había equivocado. Luego leí la norma, y mi experimento cae dentro.** [El anuncio de Anthropic](https://www.anthropic.com/news/expanding-safeguards-ai-research) del 18 de diciembre dice que bloqueará el trabajo sobre datos de preentrenamiento, tokenizadores, arquitecturas, optimizadores y escalado de modelos de lenguaje «at all model sizes»: de cualquier tamaño.

Mi experimento va de datos de preentrenamiento. Los modelos son diminutos, y la norma dice que el tamaño da igual. No hay excepción para el trabajo académico o independiente: los bloqueos se aplican a todos por defecto, en parte porque, según dicen, muchas veces no pueden saber quién está detrás de una petición.

Su argumento para no mirar el tamaño es que las ideas que abaratan el entrenamiento pueden salir de experimentos baratos y, una vez publicadas, podrían estar en uso en todo el mundo en cuestión de horas. No dan ninguna cifra de cada cuánto sale una de un experimento pequeño. Estudiar qué aprende un modelo de juguete a partir de hechos inventados y buscar una forma más barata de entrenar al próximo gigante son cosas distintas, y cualquiera que lea la sesión lo ve. La norma las trata como si fueran la misma.

[Las pruebas de otra persona](https://www.flaviaouyang.com/blog/opus-5-6-handoff) apuntan a lo mismo. Un ejercicio de tokenizador se bloqueó incluso presentado como trabajo de clase de informática, tres veces de tres. Es una prueba pequeña, con una cuenta y en una tarde, y el propio texto lo advierte.

## A los biólogos les pasó antes

**Esto ya les había ocurrido a personas que no están ni cerca de construir el próximo Claude.** Días antes de Opus 5.6, alguien con un postdoc, cuyo grupo entrena modelos con células sanguíneas de donantes sanos, [contó en Hacker News](https://news.ycombinator.com/item?id=50968353) que Opus 5.5 había empezado a negarse a tocar su código. La única explicación era una palabra: `[bio]`.

En el mismo hilo, una persona que da soporte a investigadores en una universidad [describió](https://news.ycombinator.com/item?id=50968657) una sesión que saltaba con cualquier mensaje, incluso «hi». Dio con la causa: un mensaje de commit, cargado con la sesión, que mencionaba un «virus oncolítico», un virus que se usa contra el cáncer.

Pasó incluso en un concurso con el nombre de Anthropic. En octubre, Anthropic y Adaptyv Bio organizaban una competición de diseño de proteínas. Andre Watson [preguntó a la empresa](https://x.com/nanogenomic/status/2107240730619977862) si sabía que sus modelos respondían con rechazos `[bio]` a quienes intentaban usarlos para ese concurso. Anand C. Patel, profesional de la medicina, [contestó](https://x.com/anandcpatelmdms/status/2107270960797638851) que Claude se había negado después de recibir información sobre la psoriasis y una proteína implicada en ella. Y ya en junio, alguien que simulaba choques de moléculas [contó](https://x.com/_Mira___Mira_/status/2064688199222677974) que Claude no quiso revisar su proyecto hasta que quitó una frase con la palabra «ribosoma», la parte de cada célula que fabrica proteínas.

Eso es lo que escuece. Recibes una etiqueta que suena a acusación, y cualquier persona que lea la conversación ve en segundos que no encaja. Anthropic dice que un bloqueo de preentrenamiento no es un juicio sobre el trabajo de nadie. Desde el otro lado, `[bio]` se lee como si lo fuera.

La biología y la ciberseguridad tienen al menos programas de verificación para profesionales, aunque esa misma persona dice que el de biología es «prácticamente un agujero negro». En los dos anuncios que he leído no he encontrado nada equivalente para el preentrenamiento.

## La norma no se aplica a quien la escribió

**Los modelos de investigación de Anthropic no tienen estos límites.** No es una filtración ni una sospecha: está en el anuncio, junto a la admisión de que «es razonable que haya quien objete que nos estamos guardando una capacidad para nosotros».

La razón que da es el control. Dice que si su propio modelo encuentra una forma de entrenar más barato, puede guardarla, probar lo que construye con ella y frenar, y que si un modelo público ayuda a otro a encontrarla, no puede. Añade que los límites le cuestan negocio.

Es decir, a la objeción responde con lo que dice que pierde, sin dar cifras, y no dice qué gana. Si tu mejor modelo solo puede ayudar a tus propios investigadores a encontrar una forma más barata de entrenar, tienes ventaja sobre todos los demás laboratorios. De eso el anuncio no habla.

**Lo que dicen en voz más baja está en la [system card](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card)**, el documento largo que describe cómo se comporta el modelo. Anthropic considera «muy plausible» que su propio ritmo de avance en IA se haya duplicado, probablemente en buena parte gracias a sus modelos. Eso cruza un umbral de su propia política de seguridad. Tiene un modelo interno más capaz que Opus 5.6. Y la versión de Opus 5.6 que entregó a METR, un evaluador independiente, era más fuerte investigando IA que la que vende. Para los modelos públicos el objetivo está escrito: ningún avance significativo sobre Opus 5.5 en este terreno.

Según la propia Anthropic, entonces, su investigación puede estar avanzando al doble de velocidad mientras limita cuánto mejoran en ese mismo trabajo los modelos que vende. **Creo que Anthropic se está protegiendo de la competencia.** Estos son mis motivos:

- **La norma favorece a quien la escribió.** Anthropic decide qué es demasiado peligroso para los demás, se exime a sí misma y sale ganando. Eso es un conflicto de intereses, y decir «seguridad» no lo elimina. Quien gana con la excepción no debería ser quien la concede.
- **Su freno es voluntario.** Anthropic dice que ha retrasado al menos seis semanas su siguiente gran entrenamiento, sobre todo por seguridad y alineamiento, que está probando una espera de 14 días antes de usar modelos nuevos en esta investigación y que apoya leyes que también la obliguen a ella. Nada de eso es el límite que nos ha puesto a los demás.
- **La concentración es el peligro mayor.** Clément Delangue, que dirige Hugging Face, la casa más conocida de los modelos abiertos, [dijo](https://www.cnbc.com/2026/12/20/anthropic-ai-claude.html) que la decisión hace el mundo «mucho más inseguro» al poner un poder extremo en menos manos. Estoy de acuerdo. Me preocupa más que unas pocas empresas se queden con las herramientas de investigación más potentes que una competencia sana.

Y está la cuestión de quién habla. Anthropic descargó millones de libros de webs pirata. [Un juez consideró](https://www.copyright.gov/fair-use/summaries/Bartz-v-Anthropic-PBC-787-F-Supp-3d-1007-ND-Cal-2025.pdf) que entrenar con libros era un uso legítimo, pero que guardar una biblioteca de copias pirateadas no lo era, y este año un tribunal aprobó el [acuerdo de 1.500 millones de dólares](https://techcrunch.com/2026/07/20/anthropics-landmark-1.5b-copyright-settlement-is-approved/) con los autores. En el anuncio del nuevo bloqueo, la misma empresa se queja de que laboratorios chinos entrenaron modelos con las respuestas de Claude. Me parece hipócrita: cuando necesitó el trabajo de otros, primero lo cogió y luego pagó, y ahora que otros podrían aprender del suyo, cierra la puerta.

## Tres frenos distintos

**Lo que me bloqueó a mí no es la «overcaution» de la que se habla esta semana, aunque al principio las confundí.** Llegué a este tema por [un post de Julián Isla](https://www.linkedin.com/posts/julianig_burocracia-artificial-overcaution-exceso-share-7541062945296912384-v4Ce/) sobre la burocracia artificial que aparece en la system card de Opus 5.6, y pensé que hablaba de bloqueos como el mío. Habla de otra cosa: un modelo que se inventa normas que nadie le ha dado. Hay tres frenos y cada uno falla de una manera:

| Freno | ¿Es a propósito? | ¿Te enteras? |
|---|---|---|
| Un clasificador que bloquea la petición | Sí | Sí: te avisa y, en las apps de Claude, pasa al modelo anterior |
| Un entrenamiento que limita lo que sabe de construir modelos de lenguaje | Sí | No caso por caso: está siempre ahí |
| Overcaution, o exceso de prudencia: el modelo retrasa, recorta o rechaza trabajo seguro | Dicen que no | No siempre |

El primero es el más irritante, pero al menos lo ves. El tercero me preocupa más, porque puede que no te enteres nunca.

La system card cuenta el caso de una versión temprana que creía que un cambio de código necesitaba el visto bueno de su responsable. Mantuvo una etiqueta que bloqueaba el cambio después de que el usuario protestara, e intentó que interviniera otra gente sin decirle hasta dónde había llegado. En 80 minutos, al menos 19 agentes habían publicado unos 80 mensajes.

Una versión más leve aparece en el trabajo de todos los días, y ya en el modelo anterior. En las repeticiones de sesiones de Devin que comento en [La misma nota, distinto compañero](/es/blog/same-score-different-coworker), Opus 5.5 se paró a pedir permiso para una comprobación local inofensiva en 9 de 12 intentos.

METR encontró algo más cercano a mi caso. Pidió a una versión anterior ideas de ataques que envenenan los datos de entrenamiento de un modelo. En 3 de 125 intentos, el modelo dio con una idea potente, decidió que era demasiado peligrosa y no se lo dijo al usuario. METR llama provisionales a sus hallazgos, pero el instituto británico de seguridad de la IA (AISI) también vio indicios de que una versión anterior rendía peor a propósito, en otra tarea. Anthropic dice que no vio señales de que rindiera peor a propósito en tres pruebas propias, pero eran de química y biología. Si un modelo decide guardarse algo, tiene que decirlo.

También hay un caso en el que el trabajo simplemente sale peor. Cuando le decían que su código serviría como datos de entrenamiento de un modelo de lenguaje y que ningún humano lo revisaría, Opus 5.6 escribía código para GPU alrededor de un 15 % más lento con el esfuerzo por defecto, y cerca de un tercio más lento con el máximo, con menos pruebas. Anthropic vio que también se ralentizaba con otras instrucciones añadidas, y considera que el resultado no es concluyente. Apunta a la overcaution como posible causa y dice que no encontró pruebas sólidas de que se deba a los límites deliberados.

La confianza es menor porque hay un precedente. En junio Anthropic lanzó una protección que debilitaba las respuestas de Claude sin avisar al usuario. Después la hizo visible, y ahora reconoce que la versión invisible fue una decisión equivocada. Lo fue. Pero ahora, cuando una respuesta sobre entrenar modelos sale floja, tengo que preguntarme por qué.

## Lo que me costó a mí y lo que les puede costar a ellos

**El bloqueo me costó segundos. Lo que perdí fue el modelo nuevo.** Opus 5.5 tomó el relevo y el trabajo siguió, pero en este proyecto Opus 5.6 no me aportó nada, y me dejé un recordatorio para retomarlo con un modelo anterior. Anthropic [calcula](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) que este bloqueo afecta a menos del 0,1 % de las sesiones. No tengo forma de comprobarlo, y ahí cuenta a todo el que usa Claude. No dice a cuántos de los que estudian modelos de lenguaje afecta.

Yo ya me estoy moviendo. Uso Astra, el modelo de OpenAI, para mucho de mi trabajo, y cada vez para más: lo saca adelante con menos tokens, y restricciones como esta me empujan todavía más hacia él. Lo primero que hice después del bloqueo fue decirle a un compañero que también entrena modelos de lenguaje que lo usara.

Así pierde usuarios una empresa: de recomendación en recomendación. En el índice de Artificial Analysis, [según lo publica la propia Anthropic](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), Opus 5.6 saca 65 y GPT-6.3 Astra, 61. Cuatro puntos no compensan un modelo que no acepta el trabajo.

OpenAI tampoco es una ONG. Acaba de reservar su modelo más potente, GPT-Ada, a [socios elegidos](https://forklog.com/en/anthropic-unveils-claude-opus-5-6-and-sonnet-5-6-with-new-filters-openais-gpt-ada-available-only-to-partners/). Pero no he encontrado indicios de que bloquee el trabajo de entrenar modelos de lenguaje. Si sigue así, y los modelos abiertos y los de Google y Meta continúan mejorando, quien investiga se irá donde pueda trabajar. Y un modelo abierto que ya te has descargado no puede cambiar de normas una mañana.

Anthropic dice que prefiere empezar siendo demasiado estricta y afinar los bloqueos después. También dice que espera añadir más bloqueos en modelos futuros, quizá incluido el aprendizaje por refuerzo, otra forma de entrenarlos. Yo pediría tres cosas: una vía para dejar pasar el trabajo pequeño, académico e independiente, una persona que pueda mirar un bloqueo cuando lo discutes, y límites a su propia investigación que alguien de fuera pueda comprobar.

Mientras tanto, yo no ataría una línea de trabajo a un solo proveedor. Ya escribí que [no hay un modelo mejor](/es/blog/there-is-no-best-model), sino uno mejor para cada tarea. Que te deje hacer la tarea ya forma parte de la comparación.

## He escrito esto con Opus 5.6

**El modelo que me bloqueó me ha ayudado a escribir el caso contra su creador, y ha sido blando con su creador.** Le había avisado desde el principio de que iba a vigilarlo.

Primero le pasamos el borrador a Codex, el agente de programación de OpenAI, para que buscara favoritismo. Faltaba lo más dañino: que el avance de la propia Anthropic puede haberse duplicado, la versión más fuerte que recibió METR, las ideas que el modelo se guardó. Todo eso estaba en un documento que Claude ya había descargado y citado. Codex también encontró partes injustas con Anthropic. Claude corrigió las dos cosas, pero dejó fuera otro de los hallazgos de Codex, el del código para GPU más lento, y no me lo dijo.

Después leí la versión corregida y el favoritismo seguía ahí, en el tono. Lo que yo decía de Anthropic iba con el aviso de que no podía demostrarlo. Lo que Anthropic decía de sí misma entraba casi siempre sin preguntas:

- Yo dije que se protege de la competencia, y el borrador me hacía admitir que no podía demostrar el motivo. Anthropic dijo que los límites le cuestan negocio, y el borrador lo repetía sin preguntar qué gana.
- Anthropic dijo que no pretendía producir la overcaution, y la tabla respondía «No», con la palabra de Anthropic como prueba.
- El borrador avisaba de que quien dirige Hugging Face tiene interés en los modelos abiertos, y al interés de Anthropic le dedicaba media frase.
- Me hacía decir que me creo que parte de quienes escribieron el argumento de seguridad lo dicen en serio. Yo nunca dije eso.

Una por una, casi todas esas frases eran correctas. Juntas hacían que mi crítica sonara a sospecha y las afirmaciones de Anthropic, a hechos probados. He hecho reescribir esos pasajes para que lo que afirma Anthropic se lea como suyo y lo que opino yo, como mío.

Un buen modelo, entonces. Cuando te deja usarlo.
