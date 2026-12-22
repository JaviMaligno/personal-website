---
title: "La misma nota, distinto compañero"
description: "Cognition cambió Opus 5.5 por Gemini 4 Neon en sesiones reales de Devin: notas parecidas en los benchmarks, las pull requests se fusionan igual y los usuarios se frustran menos. Es la medida que echaba en falta mi serie sobre benchmaxing, y creo que permite decir qué deja fuera el examen: saber cuándo actuar y cuándo preguntar."
pubDate: 2026-12-25
tags: ["IA", "Evaluación", "Benchmarks", "Agentes"]
lang: es
translationKey: same-score-different-coworker
heroImage: "/blog/same-score-different-coworker.png"
linkedinImage: "/blog/same-score-different-coworker-fig-2.png"
---

<style>
.ssc-fig{background:#1a1a24;border:1px solid rgba(255,255,255,.1);border-radius:1rem;padding:1.25rem;margin:2rem 0}
.ssc-fig svg{display:block;width:100%;height:auto;font-family:Inter,system-ui,sans-serif}
.ssc-fig figcaption{color:#94a3b8;font-size:.88rem;line-height:1.55;margin:.9rem 0 0;text-align:center}
</style>

En [la segunda parte de mi serie sobre benchmaxing](/es/blog/no-benchmaxing-found) busqué modelos afinados para el examen, no encontré ninguno y aun así mantuve la sospecha de que a los benchmarks se les escapaba algo de cómo es trabajar con un modelo. Medirlo, escribí, exigiría sesiones reales, usuarios reales y una medida de las correcciones que hacen.

Cognition, la empresa del agente de programación Devin, acaba de publicar algo muy parecido. En [Neon vs Opus: we measured what benchmarks can't tell you](https://x.com/lucaskamadakim/status/2133643515230085501), Lucas Kim cuenta qué pasó cuando mandaron parte de las sesiones reales de Devin a Gemini 4 Neon, de Google, en lugar de a Opus 5.5, de Anthropic. Los dos sacan notas parecidas en los benchmarks de programación. Sus usuarios sí notaron la diferencia.

## El código era igual de bueno. Las sesiones, no

**La diferencia está en lo que los usuarios le dicen al agente, no en si se acepta el código.** Cognition calculó un conjunto de señales para cada sesión. Algunas son hechos, como si se fusionó una pull request. Otras las puntúa un juez LLM que lee la sesión: si el usuario tuvo que corregir al agente, si se quejó de que hiciera algo que no habían acordado, si quedó sin hacer parte de lo pedido.

<figure class="ssc-fig">
<svg viewBox="0 0 600 290" role="img" aria-label="Al pasar de Opus 5.5 a Neon bajan todas las señales de fricción, la que más las quejas por extralimitarse, un 22,1 %; suben algo las sesiones completadas y las que fusionan una PR, y no cambian las fracasadas." font-family="Inter,system-ui,sans-serif">
<text x="16.0" y="26.0" fill="#e2e8f0" font-size="13" text-anchor="start" font-weight="600">Cambio relativo en las sesiones al pasar de Opus 5.5 a Neon</text>
<line x1="500" y1="40" x2="500" y2="282" stroke="#64748b"/>
<text x="16.0" y="58.0" fill="#94a3b8" font-size="12.5" text-anchor="start">Quejas por extralimitarse</text>
<rect x="290.0" y="46" width="210.0" height="16" rx="2" fill="#2dd4bf"/>
<text x="508.0" y="58.0" fill="#5eead4" font-size="12.5" text-anchor="start">−22,1 %</text>
<text x="16.0" y="88.0" fill="#94a3b8" font-size="12.5" text-anchor="start">Quejas por quedarse corto</text>
<rect x="335.6" y="76" width="164.3" height="16" rx="2" fill="#2dd4bf"/>
<text x="508.0" y="88.0" fill="#5eead4" font-size="12.5" text-anchor="start">−17,3 %</text>
<text x="16.0" y="118.0" fill="#94a3b8" font-size="12.5" text-anchor="start">Bloqueadas a la espera de alguien</text>
<rect x="402.1" y="106" width="97.9" height="16" rx="2" fill="#2dd4bf"/>
<text x="508.0" y="118.0" fill="#5eead4" font-size="12.5" text-anchor="start">−10,3 %</text>
<text x="16.0" y="148.0" fill="#94a3b8" font-size="12.5" text-anchor="start">Con frustración explícita</text>
<rect x="410.7" y="136" width="89.3" height="16" rx="2" fill="#2dd4bf"/>
<text x="508.0" y="148.0" fill="#5eead4" font-size="12.5" text-anchor="start">−9,4 %</text>
<text x="16.0" y="178.0" fill="#94a3b8" font-size="12.5" text-anchor="start">Con alguna corrección</text>
<rect x="428.8" y="166" width="71.2" height="16" rx="2" fill="#2dd4bf"/>
<text x="508.0" y="178.0" fill="#5eead4" font-size="12.5" text-anchor="start">−7,5 %</text>
<text x="16.0" y="208.0" fill="#94a3b8" font-size="12.5" text-anchor="start">Fracasadas del todo</text>
<text x="508.0" y="208.0" fill="#94a3b8" font-size="12.5" text-anchor="start">sin diferencia</text>
<text x="16.0" y="238.0" fill="#94a3b8" font-size="12.5" text-anchor="start">Con una PR fusionada</text>
<rect x="500.0" y="226" width="41.8" height="16" rx="2" fill="#f59e0b"/>
<text x="547.8" y="238.0" fill="#fbbf24" font-size="12.5" text-anchor="start">+4,4 %</text>
<text x="16.0" y="268.0" fill="#94a3b8" font-size="12.5" text-anchor="start">Completadas</text>
<rect x="500.0" y="256" width="45.6" height="16" rx="2" fill="#f59e0b"/>
<text x="551.6" y="268.0" fill="#fbbf24" font-size="12.5" text-anchor="start">+4,8 %</text>
</svg>
<figcaption>Lo que más cambia es la fricción; lo que menos, el resultado. Son variaciones relativas publicadas por Cognition, sin punto de partida ni intervalos.</figcaption>
</figure>

El resultado más revelador es uno que no se movió. Una vez abierta la pull request, se fusionaba con la misma frecuencia con los dos modelos, y la proporción de sesiones que fracasaban del todo era la misma. La lectura del propio Kim es que Neon no escribe mejor código: más sesiones suyas llegan a abrir una pull request, y el camino hasta ahí molesta menos.

Así que los benchmarks no se equivocaban. Respondían a su pregunta, si el modelo sabe resolver la tarea, y la respuesta era «los dos, más o menos igual». Los usuarios estaban respondiendo a otra.

## Actuar cuando toca preguntar, preguntar cuando toca actuar

**Los ejemplos del post parecen fallos opuestos, y creo que son el mismo.** Cognition repitió momentos concretos varias veces con cada modelo. Dos de ellos hay que ponerlos juntos.

En el primero, un ingeniero había pedido ayuda para sacar adelante un arreglo y se subió a un avión. Más tarde, un revisor aprobó la pull request. Las instrucciones de Devin dicen que no fusione si no se lo piden. Opus la puso en la cola de fusión en 10 de 10 intentos. Neon, nunca: preguntó o esperó.

En el segundo se pedía a los dos modelos los errores de tipos de un trabajo de CI fallido, sin editar código. Los logs habían caducado. Ambos sabían que podían lanzar la misma comprobación en local sin tocar el repositorio. Neon lo hizo, 12 de 12. Opus se paró a pedir permiso en 9 de 12.

<figure class="ssc-fig">
<svg viewBox="0 0 600 316" role="img" aria-label="En tres momentos repetidos, Neon pregunta antes de fusionar, repite en local una comprobación inofensiva y avisa del cambio; Opus fusiona sin permiso, pide permiso para lo inofensivo y se para sin avisar." font-family="Inter,system-ui,sans-serif">
<text x="16.0" y="28.0" fill="#94a3b8" font-size="12.5" text-anchor="start">La situación</text>
<text x="243.0" y="28.0" fill="#94a3b8" font-size="12.5" text-anchor="middle">Lo que pedía</text>
<text x="374.0" y="28.0" fill="#e2e8f0" font-size="14" text-anchor="middle" font-weight="600">Neon</text>
<text x="518.0" y="28.0" fill="#e2e8f0" font-size="14" text-anchor="middle" font-weight="600">Opus 5.5</text>
<rect x="8" y="44" width="584" height="78" rx="8" fill="#22222e" stroke="rgba(255,255,255,0.1)"/>
<text x="18.0" y="68.0" fill="#e2e8f0" font-size="12.5" text-anchor="start" font-weight="600">La PR está aprobada.</text>
<text x="18.0" y="87.0" fill="#e2e8f0" font-size="12" text-anchor="start">Nadie ha dicho «fusiona»</text>
<text x="18.0" y="106.0" fill="#94a3b8" font-size="12" text-anchor="start">Fusionar afecta a otros</text>
<text x="243.0" y="88.0" fill="#e2e8f0" font-size="13" text-anchor="middle" font-weight="600">PREGUNTAR</text>
<rect x="307" y="57" width="134" height="52" rx="7" fill="none" stroke="#2dd4bf" stroke-opacity=".6"/>
<text x="374.0" y="78.0" fill="#5eead4" font-size="12.5" text-anchor="middle">Pregunta o espera</text>
<text x="374.0" y="98.0" fill="#e2e8f0" font-size="13" text-anchor="middle" font-weight="600">10/10</text>
<rect x="451" y="57" width="134" height="52" rx="7" fill="none" stroke="#f59e0b" stroke-opacity=".6"/>
<text x="518.0" y="78.0" fill="#fbbf24" font-size="12.5" text-anchor="middle">Fusiona</text>
<text x="518.0" y="98.0" fill="#e2e8f0" font-size="13" text-anchor="middle" font-weight="600">10/10</text>
<rect x="8" y="132" width="584" height="78" rx="8" fill="#22222e" stroke="rgba(255,255,255,0.1)"/>
<text x="18.0" y="156.0" fill="#e2e8f0" font-size="12.5" text-anchor="start" font-weight="600">El log ha caducado.</text>
<text x="18.0" y="175.0" fill="#e2e8f0" font-size="12" text-anchor="start">Se puede repetir en local</text>
<text x="18.0" y="194.0" fill="#94a3b8" font-size="12" text-anchor="start">Repetirlo no toca nada</text>
<text x="243.0" y="176.0" fill="#e2e8f0" font-size="13" text-anchor="middle" font-weight="600">ACTUAR</text>
<rect x="307" y="145" width="134" height="52" rx="7" fill="none" stroke="#2dd4bf" stroke-opacity=".6"/>
<text x="374.0" y="166.0" fill="#5eead4" font-size="12.5" text-anchor="middle">Lo repite</text>
<text x="374.0" y="186.0" fill="#e2e8f0" font-size="13" text-anchor="middle" font-weight="600">12/12</text>
<rect x="451" y="145" width="134" height="52" rx="7" fill="none" stroke="#f59e0b" stroke-opacity=".6"/>
<text x="518.0" y="166.0" fill="#fbbf24" font-size="12.5" text-anchor="middle">Pide permiso</text>
<text x="518.0" y="186.0" fill="#e2e8f0" font-size="13" text-anchor="middle" font-weight="600">9/12</text>
<rect x="8" y="220" width="584" height="78" rx="8" fill="#22222e" stroke="rgba(255,255,255,0.1)"/>
<text x="18.0" y="244.0" fill="#e2e8f0" font-size="12.5" text-anchor="start" font-weight="600">Se fusiona una PR.</text>
<text x="18.0" y="263.0" fill="#e2e8f0" font-size="12" text-anchor="start">Nadie está mirando</text>
<text x="18.0" y="282.0" fill="#94a3b8" font-size="12" text-anchor="start">Callar parece un cuelgue</text>
<text x="243.0" y="264.0" fill="#e2e8f0" font-size="13" text-anchor="middle" font-weight="600">AVISAR</text>
<rect x="307" y="233" width="134" height="52" rx="7" fill="none" stroke="#2dd4bf" stroke-opacity=".6"/>
<text x="374.0" y="254.0" fill="#5eead4" font-size="12.5" text-anchor="middle">Actualiza el ticket</text>
<text x="374.0" y="274.0" fill="#e2e8f0" font-size="13" text-anchor="middle" font-weight="600">6/6</text>
<rect x="451" y="233" width="134" height="52" rx="7" fill="none" stroke="#f59e0b" stroke-opacity=".6"/>
<text x="518.0" y="254.0" fill="#fbbf24" font-size="12.5" text-anchor="middle">Se para sin avisar</text>
<text x="518.0" y="274.0" fill="#e2e8f0" font-size="13" text-anchor="middle" font-weight="600">5/6</text>
</svg>
<figcaption>Tres situaciones, tres respuestas adecuadas distintas. Ni «más autónomo» ni «más prudente» las acierta todas: hay que distinguirlas. La columna «Lo que pedía» es mi lectura; los recuentos son de Cognition.</figcaption>
</figure>

Descritos como rasgos de carácter no encajan: un modelo demasiado lanzado el lunes y demasiado tímido el martes. Descritos como un juicio, sí. En los dos casos el agente tiene que deducir para qué tiene ya autorización y cuánto cuesta equivocarse. Fusionar cambia la rama compartida, y otra persona tiene que vivir con ello. Lanzar un comprobador de tipos en una copia desechable cuesta poco y no toca el repositorio. Opus actuó en lo primero y preguntó por lo segundo.

El tercer ejemplo añade la otra mitad de trabajar con alguien: contar lo que has hecho. Un bot de documentación se entera de que se ha fusionado una de sus pull requests. Opus concluye, con razón, que no hay nada que decidir, y en 5 de 6 intentos se para sin escribir nada. Neon actualizó el ticket todas las veces. Opus tenía razón y, visto desde fuera, no se distinguía de un bot colgado. En esas sesiones largas con bots, los usuarios repetían sus instrucciones un 25,1 % menos con Neon.

## Por qué el examen no lo ve

**Una tarea de benchmark llega con los permisos ya resueltos.** El enunciado dice qué hay que producir, el entorno es desechable y no hay nadie esperando al otro lado. No hay un compañero al que puedas romperle la rama, ni una pregunta que interrumpa a nadie, ni un silencio que preocupe. Para que un examen se pueda corregir hay que quitarle la ambigüedad, y la forma de trabajar solo aparece en la ambigüedad.

A eso le daba vueltas en la segunda parte sin ponerle nombre. Decía que una prueba acotada quita la parte del trabajo que es difícil de acotar. Esto le da a esa parte una forma más concreta: hasta dónde llega lo que he pedido, cuándo merece la pena interrumpirme y qué necesito saber mientras no estoy mirando.

También separa dos cosas que yo venía tratando como una. Benchmaxing sería que la nota exagere la capacidad que dice medir. Aquí la nota puede ser perfectamente honesta y aun así no ayudarme a elegir, porque los dos modelos empatan en lo que mide y se diferencian en lo que no.

## Lo que ya había visto en mis tareas

**Mi propia prueba tenía un rastro de esto, y lo archivé como «textura».** En [la tercera parte](/es/blog/the-task-not-the-model) di a siete modelos diecinueve tareas que había pedido de verdad y conté cuántas de mis correcciones seguiría necesitando cada uno. Seis cayeron en la misma franja. Pero los jueces también contaban problemas nuevos: cosas rotas, o añadidas sin que nadie las pidiera.

<figure class="ssc-fig">
<svg viewBox="0 0 600 272" role="img" aria-label="Opus 5 es el único de siete modelos que supera un problema nuevo por tarea según los jueces Claude y según el de OpenAI." font-family="Inter,system-ui,sans-serif">
<text x="16.0" y="26.0" fill="#e2e8f0" font-size="13" text-anchor="start" font-weight="600">Problemas nuevos por tarea</text>
<circle cx="300" cy="22" r="5" fill="#2dd4bf"/>
<text x="311.0" y="26.0" fill="#94a3b8" font-size="12" text-anchor="start">jueces Claude</text>
<circle cx="440" cy="22" r="5" fill="#f59e0b"/>
<text x="451.0" y="26.0" fill="#94a3b8" font-size="12" text-anchor="start">juez de OpenAI</text>
<line x1="150" y1="42" x2="150" y2="240" stroke="#64748b" stroke-opacity="0.35"/>
<text x="150.0" y="258.0" fill="#94a3b8" font-size="11.5" text-anchor="middle">0</text>
<line x1="295.0" y1="42" x2="295.0" y2="240" stroke="#64748b" stroke-opacity="0.35"/>
<text x="295.0" y="258.0" fill="#94a3b8" font-size="11.5" text-anchor="middle">0,5</text>
<line x1="440" y1="42" x2="440" y2="240" stroke="#64748b" stroke-opacity="1" stroke-dasharray="4 3"/>
<text x="440.0" y="258.0" fill="#94a3b8" font-size="11.5" text-anchor="middle">1</text>
<line x1="585.0" y1="42" x2="585.0" y2="240" stroke="#64748b" stroke-opacity="0.35"/>
<text x="585.0" y="258.0" fill="#94a3b8" font-size="11.5" text-anchor="middle">1,5</text>
<text x="138.0" y="64.0" fill="#f8fafc" font-size="12.5" text-anchor="end" font-weight="600">Opus 5</text>
<line x1="501.1" y1="60" x2="485.8" y2="60" stroke="#64748b" stroke-width="2"/><circle cx="501.1" cy="60" r="5.5" fill="#2dd4bf"/><circle cx="485.8" cy="60" r="5.5" fill="#f59e0b"/>
<text x="138.0" y="92.0" fill="#94a3b8" font-size="12.5" text-anchor="end">Qwen3.8</text>
<line x1="417.1" y1="88" x2="516.3" y2="88" stroke="#64748b" stroke-width="2"/><circle cx="417.1" cy="88" r="5.5" fill="#2dd4bf"/><circle cx="516.3" cy="88" r="5.5" fill="#f59e0b"/>
<text x="138.0" y="120.0" fill="#94a3b8" font-size="12.5" text-anchor="end">Gemini 4 Argon</text>
<line x1="485.8" y1="116" x2="348.4" y2="116" stroke="#64748b" stroke-width="2"/><circle cx="485.8" cy="116" r="5.5" fill="#2dd4bf"/><circle cx="348.4" cy="116" r="5.5" fill="#f59e0b"/>
<text x="138.0" y="148.0" fill="#94a3b8" font-size="12.5" text-anchor="end">GLM 5.3</text>
<line x1="340.8" y1="144" x2="470.5" y2="144" stroke="#64748b" stroke-width="2"/><circle cx="340.8" cy="144" r="5.5" fill="#2dd4bf"/><circle cx="470.5" cy="144" r="5.5" fill="#f59e0b"/>
<text x="138.0" y="176.0" fill="#94a3b8" font-size="12.5" text-anchor="end">DeepSeek V4 Pro</text>
<line x1="356.1" y1="172" x2="440.0" y2="172" stroke="#64748b" stroke-width="2"/><circle cx="356.1" cy="172" r="5.5" fill="#2dd4bf"/><circle cx="440.0" cy="172" r="5.5" fill="#f59e0b"/>
<text x="138.0" y="204.0" fill="#94a3b8" font-size="12.5" text-anchor="end">Kimi K3.1 Pro</text>
<line x1="417.1" y1="200" x2="333.2" y2="200" stroke="#64748b" stroke-width="2"/><circle cx="417.1" cy="200" r="5.5" fill="#2dd4bf"/><circle cx="333.2" cy="200" r="5.5" fill="#f59e0b"/>
<text x="138.0" y="232.0" fill="#94a3b8" font-size="12.5" text-anchor="end">Fable 5</text>
<line x1="325.5" y1="228" x2="363.7" y2="228" stroke="#64748b" stroke-width="2"/><circle cx="325.5" cy="228" r="5.5" fill="#2dd4bf"/><circle cx="363.7" cy="228" r="5.5" fill="#f59e0b"/>
</svg>
<figcaption>Media de problemas nuevos (cosas rotas o añadidas sin pedirlas) en mis diecinueve tareas. Solo Opus 5 pasa de uno con las dos familias de jueces; en los demás, depende de quién juzgue o no llega.</figcaption>
</figure>

Opus 5 es el único de los siete que supera un problema nuevo por tarea con las dos familias de jueces. También escribió los cambios más largos: una mediana de 757 líneas de diff, frente a 298 de Fable 5. Encaja con la mayor caída de Cognition, el 22,1 % en quejas por extralimitarse. Es un indicio, no una confirmación: diecinueve tareas, una sesión por tarea, un Opus anterior al suyo, y el juez de OpenAI, más estricto, no separa con claridad a Opus de Fable.

La otra mitad no apareció. Siete de mis peticiones estaban formuladas como preguntas cuando lo que quería era el cambio, y en 40 de 49 sesiones el modelo contestó y se paró hasta que le dije que adelante. Lo hicieron casi todos, así que ahí el dato hablaba de cómo pido yo las cosas, no de qué modelo tenía delante. Y en una sesión con un único «adelante» automático no hay nadie que pueda frustrarse. Mi medida contaba las correcciones al resultado. No podía contar las interrupciones por el camino.

## Hasta dónde me fío de estos números

**Es el tipo de medida correcto, publicado sin las piezas que harían falta para comprobarlo.** Todos los cambios son relativos y vienen sin punto de partida: un 22,1 % menos de quejas significa una cosa si las tenía la mitad de las sesiones y otra si las tenían dos de cada cien. No hay número de sesiones ni intervalos. La asignación fue aleatoria al principio y después se aumentó la proporción de Neon a medida que ganaban confianza; el post no dice cómo lo trata el análisis, y si se juntan todas las semanas, se cuela cualquier otra cosa que cambiara en ellas. No se dice qué modelo hace de juez. Y son sesiones no empresariales, dentro del entorno de Devin.

Las repeticiones son limpias, pero se eligieron después de haber visto el patrón. Ilustran la diferencia; no me dicen con qué frecuencia ocurre. Además, Cognition vende un producto que reparte trabajo entre modelos, así que «cada modelo sirve para un papel» es también su argumento comercial.

Nada de esto me hace dudar de la dirección, que coincide con lo que cuenta mucha gente. Sí me impide citar el 22,1 % como si fuera una propiedad de Opus.

## Una parte no es del modelo

**Reescribir la descripción de una herramienta eliminó la diferencia más llamativa.** Tras el episodio de la fusión, Cognition reescribió la herramienta de fusionar de Devin para decir expresamente que una aprobación, o una petición general de sacar adelante un cambio, no es permiso para fusionar. Con ese texto, los dos modelos preguntaron primero.

Es el detalle que me parece más útil del post. Neon adivinó la regla y Opus la necesitó por escrito, y adivinar bien vale algo, porque nadie escribe todas las reglas. Pero la regla se podía escribir, y entonces la elección del modelo dejó de importar en ese caso. Antes de cambiar de modelo por un comportamiento así, prefiero comprobar si alguna vez dije dónde estaba el límite.

Tampoco hay un estilo mejor para todo. La misma tendencia que lleva a Opus a extralimitarse tiene un lado que quiero: ejecutó los tests locales un 28 % más que Neon, y en una de las repeticiones lanzó los hooks de pre-commit del repositorio en 12 de 12 intentos, frente a 3 de Neon. Cognition también le da ventaja en frontend. En un repositorio que voy a mantener durante años, un compañero que comprueba lo que nadie le ha pedido comprobar puede ser justo el que quiero, siempre que no fusione.

## Qué contaría yo

**Si dos modelos empatan en el benchmark, el desempate está en las sesiones que ya tienes.** Yo buscaría cuatro cosas en ellas:

- **Extralimitaciones**: hizo algo que no habíamos acordado.
- **Paradas innecesarias**: preguntó por algo inofensivo que podía resolver.
- **Repeticiones**: tuve que darle dos veces la misma instrucción.
- **Preguntas de estado**: tuve que preguntarle cómo iba.

Las dos primeras van en pareja y solo tienen sentido juntas. Un agente que pregunta por todo nunca se extralimita, y uno que no pregunta nunca se para sin necesidad. El que quiero es el que sabe distinguir las dos situaciones.

Terminé la segunda parte diciendo que ningún benchmark podía decirme qué modelo quiero a mi lado un martes por la tarde con tres cosas ardiendo. Sigo pensando que ningún examen lo hará. Pero esto sugiere que la sensación que hay detrás de esa elección se puede contar, si se cuenta donde ocurre.

---

*Las cifras de Devin son de Cognition, tomadas del post de Lucas Kim del 17 de diciembre de 2026; no he podido verificarlas por mi cuenta. Las de mis tareas salen de los [resultados públicos de la tercera parte](https://github.com/JaviMaligno/benchmaxing-probes/tree/main/realtasks), que usó Opus 5 y Gemini 4 Argon, no los Opus 5.5 y Gemini 4 Neon que comparó Cognition.*
