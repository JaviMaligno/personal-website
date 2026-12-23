---
title: "La IA también está revisando las matemáticas que dábamos por establecidas"
description: "La IA no solo hace más matemáticas resolviendo problemas abiertos. También rehace, verifica y refuta resultados que dábamos por establecidos. Lo he probado con el paper de mi doctorado: 98 correcciones, un signo que convierte una identidad en 2 = 0 y unos teoremas que se sostienen al arreglarlo."
pubDate: 2027-01-14
tags: ["IA", "Matemáticas", "Lean", "Investigación", "Verificación"]
lang: es
translationKey: ai-rechecks-settled-mathematics
heroImage: "/blog/ai-rechecks-settled-mathematics.png"
repoUrl: "https://github.com/JaviMaligno/derived-deligne-lean"
---

Hace unas semanas leí [un post sobre un preprint que habían reescrito línea a línea en Lean 4](https://lnkd.in/p/eni3h4JS), el lenguaje en el que un programa comprueba cada paso de una demostración. La traducción destapó dos errores. Uno era un mínimo que todo el mundo daba por existente.

Aquí he escrito mucho sobre la IA que resuelve problemas abiertos: [Navier–Stokes](/es/blog/navier-stokes-blows-up/), [la hipótesis del tiempo exponencial](/es/blog/exponential-time-hypothesis-falls/), [la hipótesis de Riemann](/es/blog/riemann-hypothesis-proof/). Aquel post iba de otra cosa. **La IA también está rehaciendo, verificando y a veces refutando matemáticas que se consideraban establecidas.** En diciembre, Google DeepMind publicó [Formal Papers](https://github.com/google-deepmind/formal-papers), una colección de miles de artículos ya existentes traducidos a Lean por IA.

Quería un ejemplo que pudiera juzgar desde dentro, así que usé el que mejor conozco: [el paper que salió de mi doctorado](https://arxiv.org/abs/2307.11414), escrito con mi supervisora, Constanze Roitzheim.

<style>
.arm-fig{background:#1a1a24;border:1px solid rgba(255,255,255,0.1);border-radius:1rem;padding:1.25rem 1.25rem .5rem;margin:2rem 0}
.arm-fig svg{display:block;width:100%;height:auto;font-family:'Inter',-apple-system,system-ui,sans-serif}
.arm-fig figcaption{color:#94a3b8;font-size:.85rem;margin:.9rem .25rem;text-align:center;line-height:1.55}
</style>

## Un paper que ya estaba revisado

**No era un borrador que nadie hubiera leído.** Lo revisé muchas veces, mi supervisora también, y después pasó varias revisiones externas. Nadie avisó de los errores que cuento a continuación.

El paper estudia estructuras algebraicas en las que las leyes de siempre, como la asociativa, solo se cumplen salvo una corrección, y esa corrección tiene su propia corrección, y así sucesivamente. Todas llevan signos. Intercambiar dos objetos puede costar un signo menos, y en una fórmula larga cada término lleva un exponente que suma todos los intercambios. Buena parte del trabajo consiste en llevar bien esa cuenta.

Le di la fuente a GPT-6.3 Astra, en Codex, y le pedí que hiciera de revisor: enunciado por enunciado, y sin llamar error a nada que no viniera con un contraejemplo. Tardó unos 20 minutos y marcó 48 puntos como errores. Después, tres agentes de Claude se repartieron esos 48 y los rehicieron uno a uno: 17 eran errores reales, 30 eran erratas y uno era una cuestión de convención.

## Dos igual a cero

**El error más serio estaba en una definición que habíamos introducido nosotros**, la de *J-álgebra*. Contiene una relación con un signo largo, y el signo impreso está mal.

Para verlo basta la multiplicación de los enteros. Toma el producto $x\cdot y$ e inserta «no hacer nada» en una de sus entradas. Hay dos sitios donde insertarlo, así que obtienes el producto dos veces. La relación calcula lo mismo en dos trozos, uno por entrada, y cada trozo da el producto una vez: $2 = 1 + 1$. Con el signo que imprimimos, los dos trozos tienen signos opuestos, y la relación dice $2 = 1 - 1$.

<figure class="arm-fig">
<svg viewBox="0 0 600 236" role="img" aria-label="La misma relación con dos signos. Con el signo corregido, dos inserciones equivalen a uno más uno, y dos es igual a dos. Con el signo impreso, el segundo término se resta y la relación afirma que dos es igual a cero.">
  <text x="150" y="26" text-anchor="middle" font-size="13" fill="#5eead4" font-weight="700">Signo corregido</text>
  <text x="450" y="26" text-anchor="middle" font-size="13" fill="#fbbf24" font-weight="700">Signo impreso</text>
  <line x1="300" y1="14" x2="300" y2="222" stroke="rgba(255,255,255,0.1)"/>
  <g font-size="11.5" fill="#94a3b8" text-anchor="middle">
    <text x="62" y="58">las dos</text><text x="158" y="58">entrada 1</text><text x="244" y="58">entrada 2</text>
    <text x="362" y="58">las dos</text><text x="458" y="58">entrada 1</text><text x="544" y="58">entrada 2</text>
  </g>
  <g fill="#0f1117" stroke="#2dd4bf" stroke-width="1.5">
    <rect x="26" y="70" width="72" height="62" rx="8"/><rect x="126" y="70" width="64" height="62" rx="8"/><rect x="212" y="70" width="64" height="62" rx="8"/>
  </g>
  <g fill="#0f1117" stroke="#f59e0b" stroke-width="1.5">
    <rect x="326" y="70" width="72" height="62" rx="8"/><rect x="426" y="70" width="64" height="62" rx="8"/><rect x="512" y="70" width="64" height="62" rx="8"/>
  </g>
  <g font-size="27" fill="#f8fafc" font-weight="700" text-anchor="middle">
    <text x="62" y="111">2</text><text x="158" y="111">1</text><text x="244" y="111">1</text>
    <text x="362" y="111">2</text><text x="458" y="111">1</text><text x="544" y="111">1</text>
  </g>
  <g font-size="21" text-anchor="middle" font-weight="700">
    <text x="112" y="108" fill="#94a3b8">=</text><text x="201" y="108" fill="#5eead4">+</text>
    <text x="412" y="108" fill="#94a3b8">=</text><text x="501" y="108" fill="#fbbf24">−</text>
  </g>
  <text x="150" y="186" text-anchor="middle" font-size="24" font-weight="700" fill="#5eead4">2 = 2</text>
  <text x="450" y="186" text-anchor="middle" font-size="24" font-weight="700" fill="#fbbf24">2 = 0</text>
</svg>
<figcaption>Un signo decide si la relación es cierta. El caso más pequeño que lo detecta solo usa el producto de los enteros.</figcaption>
</figure>

El origen casi decepciona. En mi tesis, una misma expresión aparece en varias sumas de la fórmula. En una de ellas escribí solo la primera mitad. El paper lo heredó.

**La estructura existe; lo que estaba mal era la fórmula que dábamos para ella.** Con el signo corregido, los resultados que dependían de él se sostienen. Pero quien hubiera usado la definición impresa para calcular habría obtenido un disparate.

## Por qué no lo vio nadie

No creo que los revisores hicieran mal su trabajo. **Comprobar signos cuesta mucho y parece aportar poco**, así que casi nadie lo hace y se asume que están bien. Probablemente yo habría asumido lo mismo con el paper de otro.

También hay una cuestión de gusto. En una conversación privada, una de las figuras de primera fila del área menospreciaba la idea de ponerse a averiguar los signos: lo que le importaba era la parte conceptual. Creo que esa parte es seguramente la más importante, y me parece bien. Pero sin los signos no tienes la verdad final, y la verdad final te puede romper el concepto.

Pasa también al máximo nivel. En octubre, OpenAI publicó 719 manuscritos escritos por un modelo interno, y [al día siguiente retiró tres por un error de signo](/es/blog/when-ai-chooses-the-questions/).

A una IA el tedio no le cuesta. Eso cambia qué comprobaciones merecen la pena, y es la parte de esta historia que va más allá de mi paper.

## De una opinión a una prueba

**Que un modelo diga «esto está mal» es una pista. Un contraejemplo o una demostración es evidencia.** Por eso el segundo paso fue formalizar el paper en Lean, con las correcciones incluidas.

La teoría general que necesita no estaba en Mathlib, la biblioteca estándar de Lean. Partimos de [lean-operads](https://github.com/landonfox00/lean-operads), una biblioteca abierta, y construimos el resto. Claude escribió el Lean y Astra lo auditó tanda a tanda, comparando lo demostrado con lo que dice el paper. Yo fijé el alcance y decidí qué debían decir los enunciados corregidos. Diez días después había unas 141.000 líneas, y [el proyecto completo](https://github.com/JaviMaligno/derived-deligne-lean) compila desde cero sin huecos ni axiomas añadidos.

La lista creció por el camino, de aquellas 48 marcas a 98 correcciones:

<figure class="arm-fig">
<svg viewBox="0 0 600 236" role="img" aria-label="Las 98 correcciones por gravedad: 40 erratas, 21 convenciones por aclarar, 19 que afectan a una definición o un enunciado, 13 errores locales de signo o índice y 5 heredadas de artículos citados.">
  <g font-size="12.5" fill="#e2e8f0" text-anchor="end">
    <text x="236" y="38">Errata</text><text x="236" y="80">Convención por aclarar</text><text x="236" y="122">Afecta a definición o enunciado</text><text x="236" y="164">Signo o índice local</text><text x="236" y="206">Heredada de un artículo citado</text>
  </g>
  <g fill="#475569">
    <rect x="250" y="22" width="300" height="24" rx="3"/><rect x="250" y="64" width="157.5" height="24" rx="3"/><rect x="250" y="190" width="37.5" height="24" rx="3"/>
  </g>
  <rect x="250" y="106" width="142.5" height="24" rx="3" fill="#f59e0b"/>
  <rect x="250" y="148" width="97.5" height="24" rx="3" fill="#2dd4bf"/>
  <g font-size="13" font-weight="700" fill="#f8fafc">
    <text x="558" y="39">40</text><text x="415" y="81">21</text><text x="400" y="123">19</text><text x="355" y="165">13</text><text x="295" y="207">5</text>
  </g>
</svg>
<figcaption>Las 98 correcciones por gravedad. La mayoría no cambia las matemáticas; 19 tocan algo que el paper define o afirma.</figcaption>
</figure>

Me sorprendieron dos cosas. **Una sola pasada no es una auditoría**: muchas correcciones solo aparecieron cuando hubo que escribir cada enunciado con la precisión que exige una máquina. Y **corregir también puede mejorar**: la demostración de un corolario tenía un hueco, y al cerrarlo salió un argumento directo que no necesita una de las hipótesis que pedíamos. La versión corregida demuestra más que la original.

## Lo que esto no garantiza

**Lean comprueba que una demostración demuestra su enunciado. No comprueba que ese enunciado sea el del paper.** Ya hablé de esa distancia con [la prueba de la hipótesis de Riemann que nadie ha leído](/es/blog/riemann-hypothesis-proof/), y aquí pasa lo mismo. La comparación la hizo otro modelo, de otra empresa, lo que reduce el riesgo sin eliminarlo.

Tampoco está todo en Lean: 46 de las 98 correcciones están comprobadas por máquina, y las demás se dedujeron sobre el papel, algunas con una parte en Lean.

Y a gran escala hace falta cautela. Los autores de Formal Papers [avisan de que esperan errores en sus formalizaciones](https://github.com/google-deepmind/formal-papers#formalization-accuracy-expect-mistakes) y de que sus notas sobre problemas no deben leerse como acusaciones de error a los artículos. Me parece correcto. Cuando una máquina dice que un paper está mal, la primera sospechosa sigue siendo la traducción. En mi caso podía distinguirlo porque el paper lo había escrito yo.

## Todavía sobre lo que ya estaba

Hace unos meses me preguntaba [qué pasa si la IA también aprende a elegir las preguntas](/es/blog/when-ai-chooses-the-questions/). Esta experiencia me da una respuesta parcial.

<figure class="arm-fig">
<svg viewBox="0 0 600 226" role="img" aria-label="La IA que resuelve va de una pregunta existente a una respuesta. La IA que audita va de un resultado existente a un resultado verificado, corregido o refutado. Las dos parten de algo que ya estaba. Una tercera fila, que llevaría a una pregunta nueva, está en discontinuo y marcada como todavía no.">
  <defs><marker id="arm-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#64748b"/></marker></defs>
  <text x="110" y="22" text-anchor="middle" font-size="11.5" fill="#94a3b8">lo que ya estaba</text>
  <text x="484" y="22" text-anchor="middle" font-size="11.5" fill="#94a3b8">lo que añade la IA</text>
  <g fill="#0f1117" stroke="#2dd4bf" stroke-width="1.5">
    <rect x="20" y="36" width="180" height="44" rx="8"/><rect x="20" y="98" width="180" height="44" rx="8"/>
    <rect x="384" y="36" width="200" height="44" rx="8"/><rect x="384" y="98" width="200" height="44" rx="8"/>
  </g>
  <rect x="384" y="160" width="200" height="44" rx="8" fill="none" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="5 5"/>
  <g font-size="13" fill="#f8fafc" text-anchor="middle">
    <text x="110" y="63">una pregunta abierta</text><text x="110" y="125">un resultado aceptado</text>
    <text x="484" y="63">una respuesta</text><text x="484" y="125" font-size="11.5">verificado, corregido o refutado</text>
  </g>
  <text x="484" y="187" text-anchor="middle" font-size="13" fill="#fbbf24">una pregunta nueva: aún no</text>
  <g stroke="#64748b" stroke-width="2" marker-end="url(#arm-a)"><path d="M204,58 H378"/><path d="M204,120 H378"/></g>
  <g font-size="12" fill="#5eead4" text-anchor="middle"><text x="291" y="50">resolver</text><text x="291" y="112">auditar</text></g>
</svg>
<figcaption>Resolver parte de una pregunta que alguien dejó; auditar, de un resultado que alguien dejó. Ninguna de las dos nos ha llevado todavía a preguntas nuevas.</figcaption>
</figure>

**Resolver y auditar parecen actividades opuestas, pero las dos trabajan sobre lo que ya se ha hecho**, sea una pregunta o un resultado. Lo más parecido a una excepción en mi paper fue aquel corolario. El modelo que encontró el hueco señaló también que el argumento podía prescindir de la hipótesis, y tenía razón. Yo decidí que merecía la pena seguir por ahí. Es una mejora real, pero sobre un enunciado que ya habíamos escrito: nadie ha salido de esto con un problema nuevo en el que trabajar.

No lo tomo como un límite permanente. Es lo que he visto hasta ahora.

Mientras tanto, hay una cantidad enorme de matemáticas que damos por establecidas porque alguien las habrá comprobado. Ahora se pueden comprobar. Si tienes un paper propio, te recomiendo empezar por ahí: nadie está en mejor posición para saber si la máquina tiene razón, y es mejor que el error lo encuentres tú.

---

*La versión corregida está en [arXiv](https://arxiv.org/abs/2307.11414). El [repositorio de Lean](https://github.com/JaviMaligno/derived-deligne-lean) incluye la formalización y la lista completa de correcciones.*
