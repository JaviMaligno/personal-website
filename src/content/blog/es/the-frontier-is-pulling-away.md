---
title: "La frontera se aleja, pero quizá tu tarea ya no la necesite"
description: "Si el mejor modelo de IA de hace un año ya hacía bien tu tarea, hoy puedes hacerla con uno abierto, quizá incluso en un portátil. La ventaja media de los líderes creció en 2026, pero cada tarea que se resuelve hace que esa ventaja valga menos."
pubDate: 2027-01-03
tags: ["IA", "Modelos abiertos", "IA local", "Anthropic", "Regulación"]
lang: es
translationKey: the-frontier-is-pulling-away
heroImage: "/blog/the-frontier-is-pulling-away.png"
---

<style>
.fpa-fig { margin: 2rem 0; }
.fpa-fig svg { width: 100%; height: auto; display: block; background: #1a1a24; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; }
.fpa-fig figcaption { color: #94a3b8; font-size: 0.9rem; margin-top: 0.6rem; line-height: 1.5; }
</style>

Hoy puedes descargarte un modelo de IA, apagar el wifi y ponerlo a escribir código en tu portátil. Hace falta un buen portátil, pero se acerca al mejor modelo que podías alquilar hace un año.

Los mejores modelos no se han quedado esperando, y en 2026 su ventaja media creció. Eso es lo que llama la atención, y lo he medido. Pero creo que hay algo más importante: si hace un año un modelo ya hacía tu tarea lo bastante bien, hoy probablemente ya no necesitas uno cerrado para hacerla.

## Tres fronteras

**No hay una frontera de capacidad en IA, hay tres.** Ya he usado esa palabra para hablar del [equilibrio entre coste, calidad y velocidad](/es/blog/there-is-no-best-model). Aquí significa algo más sencillo: el modelo más capaz de cada tipo.

- **Cerrada.** El mejor modelo que puedes usar a través de la aplicación o el servicio de una empresa. El modelo en sí nunca lo tienes.
- **Abierta.** El mejor modelo que puedes descargar y ejecutar por tu cuenta. Los mejores necesitan un servidor, y algunas licencias limitan el uso comercial.
- **De portátil.** El mejor modelo abierto lo bastante pequeño para un buen portátil.

Para compararlas he usado el [Epoch Capabilities Index](https://epoch.ai/eci), o ECI, que convierte los resultados de muchas pruebas en una sola puntuación. Los datos los publica Epoch AI, una organización de investigación. Para hacerse una idea de la escala, Claude 3.5 Sonnet, de 2024, tiene 130 puntos, y GPT-5, de 2025, tiene 150.

Para el portátil he seguido [el análisis de Epoch del 22 de diciembre](https://epoch.ai/data-insights/laptop-open-models-eci-gap): modelos de menos de 40.000 millones de parámetros. Epoch probó tres de los más recientes en un MacBook Pro con 48 GB de memoria. Ese equipo cuesta 3.299 dólares, así que hablamos de un buen portátil, no del de cualquiera.

<figure class="fpa-fig">
<svg viewBox="0 0 600 336" role="img" aria-label="Capacidad del mejor modelo cerrado, el mejor abierto y el mejor de tamaño portátil entre 2024 y 2026. Las tres líneas suben. La cerrada acaba en 174,7, la abierta en 161,1 y la de portátil en 156,8.">
  <g font-family="system-ui,-apple-system,sans-serif">
    <line x1="50" y1="263" x2="530" y2="263" stroke="rgba(255,255,255,0.08)"/><text x="42" y="267" text-anchor="end" fill="#94a3b8" font-size="11">120</text>
    <line x1="50" y1="189" x2="530" y2="189" stroke="rgba(255,255,255,0.08)"/><text x="42" y="193" text-anchor="end" fill="#94a3b8" font-size="11">140</text>
    <line x1="50" y1="114" x2="530" y2="114" stroke="rgba(255,255,255,0.08)"/><text x="42" y="118" text-anchor="end" fill="#94a3b8" font-size="11">160</text>
    <line x1="50" y1="40" x2="530" y2="40" stroke="rgba(255,255,255,0.08)"/><text x="42" y="44" text-anchor="end" fill="#94a3b8" font-size="11">180</text>
    <text x="50" y="322" fill="#94a3b8" font-size="11.5">2024</text>
    <text x="212" y="322" fill="#94a3b8" font-size="11.5">2025</text>
    <text x="373" y="322" fill="#94a3b8" font-size="11.5">2026</text>
    <text x="50" y="20" fill="#94a3b8" font-size="11.5">capacidad (puntos ECI)</text>
    <path d="M50,252.6 H60.6 V244.4 H76.1 V240.9 H93.8 V239.6 H108.8 V231.1 H125.6 V225.7 H162.8 V213.0 H162.8 V206.5 H205.3 V184.8 H235.8 V183.9 H251.3 V172.6 H258.4 V169.8 H258.4 V163.0 H282.7 V161.4 H308.4 V151.4 H335.3 V145.9 H353.9 V141.4 H364.1 V135.2 H364.1 V124.6 H401.3 V122.9 H401.3 V113.2 H422.9 V103.1 H443.7 V100.8 H463.6 V98.5 H480.9 V91.0 H481.8 V79.3 H511.4 V69.4 H525.6 V59.8 H530.0 V59.7 H530.0" fill="none" stroke="#f59e0b" stroke-width="2.4"/>
    <text x="538" y="64" fill="#f59e0b" font-size="13" font-weight="700">174,7</text>
    <line x1="330" y1="236" x2="352" y2="236" stroke="#f59e0b" stroke-width="2.4"/><text x="360" y="240" fill="#e2e8f0" font-size="12">mejor modelo cerrado</text>
    <path d="M50,287.3 H97.3 V266.2 H97.8 V257.0 H119.9 V252.7 H140.2 V244.0 H140.2 V232.3 H203.1 V226.8 H209.3 V219.3 H220.3 V193.6 H276.9 V185.4 H302.6 V175.3 H331.8 V172.1 H348.6 V167.1 H359.7 V166.5 H384.9 V157.1 H415.9 V150.1 H421.6 V145.8 H446.8 V140.3 H460.1 V120.4 H501.2 V118.9 H503.9 V110.3 H530.0" fill="none" stroke="#2dd4bf" stroke-width="2.4"/>
    <text x="538" y="114" fill="#2dd4bf" font-size="13" font-weight="700">161,1</text>
    <line x1="330" y1="256" x2="352" y2="256" stroke="#2dd4bf" stroke-width="2.4"/><text x="360" y="260" fill="#e2e8f0" font-size="12">mejor modelo abierto</text>
    <path d="M100.0,277.1 H127.4 V266.4 H203.1 V226.8 H239.8 V202.1 H264.1 V200.8 H304.8 V195.7 H397.3 V174.2 H413.6 V166.8 H422.5 V163.8 H472.9 V148.8 H516.3 V147.9 H528.7 V133.7 H528.7 V126.1 H530.0" fill="none" stroke="#e2e8f0" stroke-width="2.4"/>
    <text x="538" y="134" fill="#e2e8f0" font-size="13" font-weight="700">156,8</text>
    <line x1="330" y1="276" x2="352" y2="276" stroke="#e2e8f0" stroke-width="2.4"/><text x="360" y="280" fill="#e2e8f0" font-size="12">mejor modelo de portátil</text>
  </g>
</svg>
<figcaption>Cada escalón es un nuevo récord. Las tres líneas suben y, en puntos, la cerrada ha tomado más ventaja. El último salto de la línea del portátil es Muse Glimmer 1.5, que Meta publicó el 18 de diciembre.</figcaption>
</figure>

A 21 de diciembre, el mejor modelo de portátil es Muse Glimmer 1.5, de Meta. La versión comprimida, que es la que usarías de verdad, tiene 154,8 puntos. Hace un año, el mejor modelo que podías alquilar era GPT-5.2 Pro, de OpenAI, con 157,2, y el GPT-5.2 normal tenía 154,4. **Un portátil ya se acerca a lo que hacían hace un año los mejores modelos en la nube.**

## Lo que importa es tu tarea

**Si el mejor modelo de hace un año ya hacía tu tarea lo bastante bien, para esa tarea ya no dependes de los cerrados.** Un modelo mejor puede aportar poco a un trabajo que ya sale bien. Así que la distancia que importa no es la que hay de tu portátil a la frontera, sino la que hay de tu portátil a lo que pide tu tarea.

<figure class="fpa-fig">
<svg viewBox="0 0 600 162" role="img" aria-label="El mismo nivel de capacidad llegó tres veces: a un modelo cerrado en diciembre de 2025, a uno abierto siete meses después, en julio de 2026, y a uno de portátil doce meses después, en diciembre de 2026.">
  <g font-family="system-ui,-apple-system,sans-serif">
    <text x="24" y="28" fill="#94a3b8" font-size="12">primer modelo que alcanza el nivel de GPT-5.2 (154,4 puntos)</text>
    <line x1="60" y1="92" x2="520" y2="92" stroke="#64748b" stroke-width="2"/>
    <circle cx="60" cy="92" r="9" fill="#f59e0b"/><text x="24" y="70" text-anchor="start" fill="#f8fafc" font-size="14" font-weight="700">Mejor modelo cerrado</text><text x="24" y="124" text-anchor="start" fill="#e2e8f0" font-size="12.5">diciembre de 2025</text><text x="24" y="142" text-anchor="start" fill="#94a3b8" font-size="12"></text>
    <circle cx="328" cy="92" r="9" fill="#2dd4bf"/><text x="328" y="70" text-anchor="middle" fill="#f8fafc" font-size="14" font-weight="700">Mejor modelo abierto</text><text x="328" y="124" text-anchor="middle" fill="#e2e8f0" font-size="12.5">julio de 2026</text><text x="328" y="142" text-anchor="middle" fill="#94a3b8" font-size="12">7 meses después</text>
    <circle cx="520" cy="92" r="9" fill="#e2e8f0"/><text x="576" y="70" text-anchor="end" fill="#f8fafc" font-size="14" font-weight="700">Modelo de portátil</text><text x="576" y="124" text-anchor="end" fill="#e2e8f0" font-size="12.5">diciembre de 2026</text><text x="576" y="142" text-anchor="end" fill="#94a3b8" font-size="12">12 meses después</text>
  </g>
</svg>
<figcaption>El mismo nivel, tres veces. Primero solo lo puedes alquilar, luego lo puedes descargar y al final cabe en un portátil.</figcaption>
</figure>

La puntuación resume muchas pruebas, así que llegar al mismo nivel no garantiza el mismo resultado en tu tarea. Hay que probarlo. Pero el orden se repite: lo que solo podía hacer un modelo cerrado acaba en uno que te puedes descargar.

En mi propio trabajo he visto una tarea llegar a ese punto. En [el clasificador con el que comparé dos modelos](/es/blog/there-is-no-best-model), el más nuevo costaba diez veces más por token, y los dos acertaron los mismos seis casos de seis. Los dos eran cerrados, y ahí no he probado uno de portátil. Pero en esos casos un modelo más capaz ya no me daba mejores respuestas.

**Cuantas más tareas lleguen a ese punto, menos valdrá la ventaja de los mejores modelos.** Seguirá mereciendo la pena pagarlos para las difíciles, las que ningún modelo hace bien todavía. Ahí es donde cuenta la distancia.

## La distancia media creció en 2026

**En puntos, 2026 tuvo la mayor distancia media de los tres años, tanto para los modelos abiertos como para los de portátil.** He comparado el mejor modelo cerrado de cada día con el mejor abierto y el mejor de portátil, en los mismos meses de cada año.

<figure class="fpa-fig">
<svg viewBox="0 0 600 190" role="img" aria-label="Distancia media al mejor modelo cerrado, de abril a diciembre de cada año. Modelos abiertos: 5,7 puntos en 2024, 6,8 en 2025 y 10,0 en 2026. Modelos de portátil: 13,0, 12,1 y 17,9.">
  <g font-family="system-ui,-apple-system,sans-serif">
    <text x="24" y="26" fill="#94a3b8" font-size="12">distancia media al mejor modelo cerrado, en puntos</text>
    <text x="24" y="54" fill="#f8fafc" font-size="14" font-weight="700">Mejor modelo abierto</text>
    <text x="24" y="87" fill="#94a3b8" font-size="12">2024</text><rect x="62" y="70" width="58" height="24" rx="3" fill="#2dd4bf" fill-opacity="0.45"/><text x="128" y="87" fill="#f8fafc" font-size="13">5,7</text>
    <text x="24" y="123" fill="#94a3b8" font-size="12">2025</text><rect x="62" y="106" width="69" height="24" rx="3" fill="#2dd4bf" fill-opacity="0.45"/><text x="139" y="123" fill="#f8fafc" font-size="13">6,8</text>
    <text x="24" y="159" fill="#94a3b8" font-size="12">2026</text><rect x="62" y="142" width="102" height="24" rx="3" fill="#2dd4bf" fill-opacity="1"/><text x="172" y="159" fill="#f8fafc" font-size="13">10,0</text>
    <text x="312" y="54" fill="#f8fafc" font-size="14" font-weight="700">Mejor modelo de portátil</text>
    <text x="312" y="87" fill="#94a3b8" font-size="12">2024</text><rect x="350" y="70" width="132" height="24" rx="3" fill="#e2e8f0" fill-opacity="0.45"/><text x="490" y="87" fill="#f8fafc" font-size="13">13,0</text>
    <text x="312" y="123" fill="#94a3b8" font-size="12">2025</text><rect x="350" y="106" width="123" height="24" rx="3" fill="#e2e8f0" fill-opacity="0.45"/><text x="481" y="123" fill="#f8fafc" font-size="13">12,1</text>
    <text x="312" y="159" fill="#94a3b8" font-size="12">2026</text><rect x="350" y="142" width="182" height="24" rx="3" fill="#e2e8f0" fill-opacity="1"/><text x="540" y="159" fill="#f8fafc" font-size="13">17,9</text>
  </g>
</svg>
<figcaption>Media del 23 de abril al 21 de diciembre, el periodo en el que los tres años tienen un modelo de portátil en los datos de Epoch.</figcaption>
</figure>

No todas las formas de mirarlo coinciden, y conviene saber dónde:

- **El 21 de diciembre el portátil estaba un poco más cerca que un año antes:** a 17,9 puntos, frente a 19,1. Cuatro días antes estaba a 23,7. Al día siguiente Meta publicó su modelo y recortó casi seis puntos de golpe.
- **En meses, 2024 fue peor.** El mejor modelo abierto de hoy puntúa más o menos como los mejores cerrados de hace ocho meses. El de portátil, como los de hace unos doce. En 2024 el retraso medio era mayor en los dos casos.

Las puntuaciones son estimaciones con un margen de error. He repetido el cálculo 300 veces moviendo las puntuaciones según ese margen, y 2026 siguió teniendo la mayor distancia media en todas las repeticiones para los modelos abiertos y en 297 para los de portátil. Es una comprobación aproximada, porque trata los errores como independientes.

Otra medida apunta en la misma dirección para los modelos abiertos. En Arena, donde la gente vota la mejor de dos respuestas, la ventaja del mejor modelo cerrado pasó de 174 puntos en mayo de 2023 a 7 en agosto de 2024, y volvió a subir hasta 49 en marzo de 2026, según el [AI Index de Stanford](https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_2_technical.pdf).

Dos detalles me sorprendieron:

- **El portátil está cerca de la frontera abierta.** El modelo completo de Meta está a 4,3 puntos del mejor abierto, y la versión comprimida, a 6,3. Los dos están mucho más lejos de los cerrados.
- **La distancia depende de la tarea.** En dos pruebas de programación es de unos cinco o seis meses. En una prueba de conocimientos sin poder consultar nada, es de más de dos años.

<figure class="fpa-fig">
<svg viewBox="0 0 600 232" role="img" aria-label="Meses de retraso del mejor modelo de portátil respecto a la frontera según la tarea: al menos 5,0 al programar, 6,4 en trabajo de terminal, al menos 6,7 en razonamiento técnico y 28,5 al recordar datos sin conexión.">
  <g font-family="system-ui,-apple-system,sans-serif">
    <text x="24" y="30" fill="#e2e8f0" font-size="13">Programar (FrontierCode 2.0)</text><rect x="24" y="38" width="72" height="18" rx="3" fill="#2dd4bf"/><text x="104" y="52" fill="#f8fafc" font-size="13">al menos 5,0 meses</text>
    <text x="24" y="82" fill="#e2e8f0" font-size="13">Trabajo en terminal (Terminal-Bench 4.1)</text><rect x="24" y="90" width="93" height="18" rx="3" fill="#2dd4bf"/><text x="125" y="104" fill="#f8fafc" font-size="13">6,4 meses</text>
    <text x="24" y="134" fill="#e2e8f0" font-size="13">Razonamiento técnico (CritPt v2)</text><rect x="24" y="142" width="97" height="18" rx="3" fill="#2dd4bf"/><text x="129" y="156" fill="#f8fafc" font-size="13">al menos 6,7 meses</text>
    <text x="24" y="186" fill="#e2e8f0" font-size="13">Recordar datos (SimpleQA Verified)</text><rect x="24" y="194" width="413" height="18" rx="3" fill="#f59e0b"/><text x="445" y="208" fill="#f8fafc" font-size="13">28,5 meses</text>
  </g>
</svg>
<figcaption>Meses de retraso respecto a la frontera según la tarea, <a href="https://epoch.ai/data-insights/laptop-open-models-eci-gap">medidos por Epoch</a> a 21 de diciembre, con el mejor modelo de tamaño portátil en cada prueba. «Al menos» significa que algunos modelos de frontera no tienen puntuación publicada en ella.</figcaption>
</figure>

En los datos de Epoch, los modelos más grandes recuerdan más datos, y ser más nuevo apenas ayuda. Así que, si usas un modelo local, dale un buscador o tus propios documentos en vez de fiarte de su memoria.

## De qué depende la distancia

**Que haya competencia no garantiza que la distancia se cierre.** En 2026 OpenAI y Anthropic se turnaron en cabeza, y la distancia media creció. La competencia empuja a los que van detrás, y también a los líderes. Para que la distancia se cierre, los demás tienen que mejorar más rápido, ya sea aprendiendo de los líderes o encontrando mejores métodos por su cuenta. Hay cuatro cosas que me parecen las más importantes.

**La potencia de cálculo.** Epoch estima que en 2025 Anthropic [gastó en ella más de diez veces](https://epoch.ai/gradient-updates/keeping-up-with-the-gpts) lo que MiniMax y Zhipu, dos laboratorios chinos que publican modelos abiertos, juntos. La ventaja de OpenAI era aún mayor.

**Aprender de un modelo mejor.** Entrenar un modelo con las respuestas de otro se llama destilación. [Una prueba de la propia Anthropic](https://www.anthropic.com/news/distillation-defenses) muestra lo que puede aportar. Un modelo entrenado con el razonamiento escrito completo de Claude Opus 4.8 resolvió el 80,4 % de un conjunto de tareas de programación. Entrenado con resúmenes de ese razonamiento, el 71,8 %.

**Los chips.** Tres de los cuatro mejores modelos abiertos son de empresas chinas: Moonshot, Tencent y DeepSeek. Limitar los chips que pueden conseguir puede limitar también los modelos abiertos que nos descargamos los demás.

**Quién paga, y por qué.** Que haya grandes empresas no siempre significa IA cerrada. Los récords de portátil de 2026 son de Alibaba, Google, Meta y una startup, Thinking Machines. Publican estos modelos porque les conviene, y pueden dejar de hacerlo.

## Dónde entra Anthropic

**Anthropic compite en esta carrera y a la vez propone sus reglas.** Ya conté [cómo su modelo más nuevo bloqueó mi propio experimento](/es/blog/what-good-is-a-model-you-cant-use). Aquello forma parte de algo más amplio.

Lo que ya hace:

- **Pone más difícil aprender de sus modelos.** Según sus propios cálculos, y en su propia plataforma, quienes destilan a Claude se llevan ahora entre un 90 y un 99 % menos de datos. Admite que sus filtros a veces bloquean peticiones legítimas, menos de una de cada mil según sus cuentas, y que esas también las cobra.
- **Se guarda algunas capacidades de investigación en IA.** [Según cuenta ella misma](https://www.anthropic.com/news/expanding-safeguards-ai-research), desde noviembre entrena sus modelos públicos para que mejoren más despacio en construir modelos de lenguaje. Opus 5.6 bloquea además la investigación sobre preentrenamiento, la primera fase de esa construcción. En las aplicaciones de Anthropic, responde en su lugar un modelo anterior. «Nuestros modelos internos de investigación no tienen estos límites», dice.

Lo que pide a los gobiernos:

- **[Pruebas de seguridad obligatorias](https://www.anthropic.com/news/position-open-weights-models)** para todo modelo «suficientemente capaz», abierto o cerrado.
- **[Poder para bloquear](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)** lanzamientos y entrenamientos internos, y una espera inicial de «quizá 60 a 90 días» antes de que un modelo mucho mejor pueda ayudar a construir el siguiente. La espera que Anthropic está probando consigo misma es de 14 días.
- **Límites más duros al acceso de China** a los chips, a las máquinas que los fabrican y a centros de datos en el extranjero, y medidas contra la destilación a gran escala.
- **[Una excepción a las leyes de competencia](https://darioamodei.com/post/we-must-pace-the-frontier)**, limitada, para que empresas de IA rivales puedan tener ciertas conversaciones sobre seguridad.

Anthropic dice que nunca ha pedido prohibir los modelos abiertos, y no he encontrado nada que lo contradiga. Lo que me preocupa es otra cosa. Una empresa que alquila su modelo puede vigilar cómo se usa, corregirlo y apagarlo. Un modelo descargado no se puede retirar, como señala la propia Anthropic. Si los reguladores premian ese tipo de control, quien publica un modelo parte con una desventaja que no puede arreglar.

Y ese control tiene otra cara. En junio Anthropic debilitó algunas respuestas de Claude sin avisar a los usuarios afectados. Después hizo visible el cambio y reconoció que ocultarlo fue «la decisión equivocada». Eso no le puede pasar a una copia que tienes en tu propio disco.

**Si Anthropic se sale con la suya y solo las grandes tecnológicas pueden desarrollar IA puntera, creo que la distancia aumentará.** Menos empresas decidirían qué se publica, y habría menos formas de alcanzar a los líderes. No puedo demostrarlo, porque no ha pasado. Pero Anthropic ya está [proponiendo cómo medir](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) cuándo deberían frenar los líderes, a partir de una idea del jefe científico de OpenAI. Las dos empresas tienen intereses económicos en dónde quede esa línea. Debería trazarla alguien independiente.

## Los mejores argumentos en contra

**El más fuerte es que estas reglas podrían reducir la distancia.** Si solo tienen que esperar los líderes, los demás ganan tiempo. Anthropic dice que ya ha retrasado al menos seis semanas su próximo gran entrenamiento, aunque su investigación a menor escala siguió. Y [su propuesta de junio](https://www-cdn.anthropic.com/files/4zrzovbb/website/0a58d567024a8b448ff15158ebc3625328dfcc1f.pdf) deja fuera a muchos laboratorios pequeños: afecta a las empresas que entrenan modelos muy grandes y que, además, ingresan más de 500 millones de dólares al año por IA o gastan más de 1.000 millones en investigación y desarrollo de IA. Su propuesta posterior, la de la espera, habla de empresas en la frontera o cerca de ella y no da cifras.

**El segundo es que el peligro no es inventado.** El AI Security Institute, del Gobierno británico, [comparó Kimi K3.1 Pro](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges), el mejor modelo abierto, con Claude Mythos 5, publicado en junio. Al atacar tres redes simuladas, Kimi obtuvo resultados parecidos a los de Claude, que hizo la prueba con las protecciones desactivadas. Kimi lo puede descargar cualquiera desde noviembre. Ninguno de los dos superó la prueba más difícil; otros más nuevos de OpenAI sí.

Acepto los dos, y no me hacen cambiar de opinión. Que la distancia se redujera no haría justa una regla injusta. Yo querría pocas reglas, y las mismas para todos. Si son desiguales, son injustas. Y si son muchas, aunque sean iguales, perjudican más a los pequeños, que tienen menos gente y menos dinero para cumplirlas.

## Qué mirar en 2027

**Estas son las señales que me dirían hacia dónde va:**

- **Si un modelo de portátil alcanza a Claude Fable 5,** el mejor modelo cerrado del pasado junio. Si la tendencia se mantiene, Epoch lo espera hacia mitad de año, entre mayo y noviembre.
- **Si Meta, Alibaba y Google siguen publicando buenos modelos,** o solo los que ya no les importan.
- **Si un modelo abierto pasa una prueba obligatoria** a un coste que un laboratorio pequeño pueda pagar, en caso de que esas pruebas lleguen.
- **Si los modelos internos de los laboratorios se alejan de los que venden.** Esa distancia no sale en ninguna de mis gráficas.

La distancia puede seguir creciendo y, aun así, importarte menos cada año, porque cada vez más de lo que haces estará ya resuelto. Así que, antes de pagar por el mejor modelo, mira si tu tarea lo necesita. Prueba uno abierto o uno local con tu propio trabajo. Si te sirve, puedes guardarte una copia y usarla sin conexión, y la empresa que lo publicó no podrá cambiarla ni apagarla.

---

*El cálculo y las figuras están en [el repositorio de la web](https://github.com/JaviMaligno/personal-website/tree/main/scripts/blog/frontier-gaps), con los datos de Epoch AI (CC BY) a 21 de diciembre de 2026. Uso las fechas de lanzamiento de Epoch, que a veces son anteriores a que se pueda descargar el modelo, y sus puntuaciones de los modelos completos, no de los comprimidos. Dejo fuera GPT-Ada, que OpenAI solo ofrece a socios seleccionados y que haría las dos distancias finales 2,6 puntos mayores. He escrito esto con Claude, que es de Anthropic, así que le pedí a Codex, el agente de OpenAI, que investigara por separado la parte sobre Anthropic y que revisara el borrador en busca de favoritismo.*
