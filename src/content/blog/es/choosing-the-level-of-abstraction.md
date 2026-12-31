---
title: "Los LLM saben abstraer. Lo difícil es elegir el nivel"
description: "Un post que leí dice que el pensamiento abstracto se les sigue escapando a los LLM. En la formalización del paper de mi doctorado, el agente subió al caso general en menos de dos horas en cuanto se lo pedí. Lo que no hizo fue decidir que ese nivel importaba, y en mi proyecto de filosofía falló en las dos direcciones."
pubDate: 2027-01-16
tags: ["IA", "Agentes", "Abstracción", "Matemáticas", "Filosofía"]
lang: es
translationKey: choosing-the-level-of-abstraction
heroImage: "/blog/choosing-the-level-of-abstraction.png"
linkedinImage: "/blog/choosing-the-level-of-abstraction-fig-2.png"
---

Tero Heinonen escribió [un post](https://www.linkedin.com/posts/teroheinonen_abstract-thinking-remains-elusive-for-llms-activity-7542828042403041280-7giW) que empieza así: «El pensamiento abstracto se les sigue escapando a los LLM. No es de extrañar; a los humanos también nos cuesta». Tiene un proceso de desarrollo que funciona muy bien para un público técnico, y le cuesta que un modelo lo abstraiga en algo que puedan usar otros. Cita a Claude Opus 5.6 explicando su propio fallo: «Entiendo los niveles cuando pienso en ellos, pero resbalo cuando construyo». Su conclusión es que los modelos ya nos ganan manejando complejidad y que, por ahora, los que mejor abstraemos seguimos siendo los humanos.

Reconozco el resbalón. Ya he escrito sobre abstracción en código: [los agentes reúnen en un solo sitio la lógica repetida cuando se lo pides](/es/blog/ask-the-agent-to-refactor/), y mucho menos cuando solo dejas escrita la regla. Pero quitar copias es la forma más modesta de abstraer. Tengo dos proyectos donde la cosa va mucho más allá, así que he vuelto a sus sesiones, las de Claude Code y las de Codex. Uno es la formalización del paper de mi doctorado. El otro es [una ontología filosófica](https://github.com/JaviMaligno/god-ontology), una investigación sobre qué existe y qué depende de qué.

**Lo que he encontrado no es un modelo que no sepa abstraer. Es un modelo que no sabe qué nivel necesita el trabajo.**

## Lo que esconde una abstracción

Hace meses, en una de las primeras conversaciones de la ontología, discutía con el modelo si la realidad es simple porque las matemáticas parecen simples. Le dije que esa simplicidad aparente «no es más que un producto de la abstracción». En [teoría de grupos](https://es.wikipedia.org/wiki/Teor%C3%ADa_de_grupos), un símbolo para el inverso condensa todo un concepto. En [homología](https://es.wikipedia.org/wiki/Homolog%C3%ADa_%28matem%C3%A1tica%29), un solo símbolo contiene un grupo entero. La complejidad sigue ahí. La comprimimos porque nuestra mente necesita conceptos con los que trabajar.

**Abstraer es, entonces, elegir qué diferencias olvidar.** Si olvidas pocas, tienes una lista de casos. Si olvidas demasiadas, tienes una palabra que ya no dice nada. La cantidad justa depende de para qué quieres el concepto, y esa es la parte que ha resultado difícil de delegar.

## Un punto razonable para parar

En diciembre puse a unos agentes a traducir [el paper de mi doctorado](https://arxiv.org/abs/2307.11414) a Lean, un lenguaje en el que un programa comprueba cada paso de una demostración. Esa historia la cuento en [otro artículo](/es/blog/ai-rechecks-settled-mathematics/). Aquí me interesa un día.

El paper trata de operaciones que admiten cualquier número de entradas. Un agente de Claude coordinaba el trabajo y otros escribían las demostraciones. La mañana del 14, el coordinador me informó de que un resultado clave estaba probado para operaciones de hasta tres entradas. A partir de ahí, decía, cada entrada nueva multiplicaba el trabajo. «Me parece el punto razonable para parar, pero es decisión tuya».

Le contesté que quería también el caso general. Estaba integrado 1 hora y 51 minutos después. Ocupó 2.304 líneas. Las dos tandas anteriores, que contenían las versiones de hasta tres, habían ocupado 2.185 entre las dos.

Ese día pasó dos veces más:

<style>
.lvl-fig{background:#1a1a24;border:1px solid rgba(255,255,255,0.1);border-radius:1rem;padding:1.25rem 1.25rem .5rem;margin:2rem 0}
.lvl-fig svg{display:block;width:100%;height:auto;font-family:'Inter',-apple-system,system-ui,sans-serif}
.lvl-fig figcaption{color:#94a3b8;font-size:.85rem;margin:.9rem .25rem;text-align:center;line-height:1.55}
</style>

<figure class="lvl-fig">
<svg viewBox="0 0 600 306" role="img" aria-label="Tres veces en un mismo día el agente se paró en un nivel concreto, pedí el general y lo construyó. Las operaciones de hasta tres entradas pasaron a cualquier número de entradas en 1 hora y 51 minutos. Las familias de fórmulas pasaron a objetos construidos en 1 hora y 18 minutos. Los casos concretos tuvieron la primera parte de su capa abstracta en 2 horas y 33 minutos.">
  <g font-size="12" font-weight="600" text-anchor="middle"><text x="105" y="22" fill="#94a3b8">dónde se paró</text><text x="300" y="22" fill="#fbbf24">qué le dije</text><text x="495" y="22" fill="#5eead4">qué construyó después</text></g>
  <rect x="10" y="38" width="190" height="68" rx="8" fill="#232334" stroke="#64748b"/>
  <rect x="400" y="38" width="190" height="68" rx="8" fill="#232334" stroke="#2dd4bf"/>
  <path d="M206 82 H386" stroke="#f59e0b" stroke-width="1.5"/><path d="M386 77 L395 82 L386 87 Z" fill="#f59e0b"/>
  <g font-size="12" text-anchor="middle"><text x="105" y="67" fill="#e2e8f0">hasta 3 entradas</text><text x="105" y="86" fill="#94a3b8" font-size="11">«punto razonable para parar»</text><text x="300" y="70" fill="#fbbf24" font-size="11">la general también</text><text x="300" y="100" fill="#e2e8f0" font-size="12" font-weight="600">1 h 51 min</text><text x="495" y="67" fill="#e2e8f0">cualquier nº de entradas</text><text x="495" y="86" fill="#94a3b8" font-size="11">un solo teorema</text></g>
  <rect x="10" y="126" width="190" height="68" rx="8" fill="#232334" stroke="#64748b"/>
  <rect x="400" y="126" width="190" height="68" rx="8" fill="#232334" stroke="#2dd4bf"/>
  <path d="M206 170 H386" stroke="#f59e0b" stroke-width="1.5"/><path d="M386 165 L395 170 L386 175 Z" fill="#f59e0b"/>
  <g font-size="12" text-anchor="middle"><text x="105" y="155" fill="#e2e8f0">familias de fórmulas</text><text x="105" y="174" fill="#94a3b8" font-size="11">«no sin que lo pidas»</text><text x="300" y="158" fill="#fbbf24" font-size="11">¿y como objetos?</text><text x="300" y="188" fill="#e2e8f0" font-size="12" font-weight="600">1 h 18 min</text><text x="495" y="155" fill="#e2e8f0">los propios objetos</text><text x="495" y="174" fill="#94a3b8" font-size="11">con sus aplicaciones</text></g>
  <rect x="10" y="214" width="190" height="68" rx="8" fill="#232334" stroke="#64748b"/>
  <rect x="400" y="214" width="190" height="68" rx="8" fill="#232334" stroke="#2dd4bf"/>
  <path d="M206 258 H386" stroke="#f59e0b" stroke-width="1.5"/><path d="M386 253 L395 258 L386 263 Z" fill="#f59e0b"/>
  <g font-size="12" text-anchor="middle"><text x="105" y="243" fill="#e2e8f0">los casos concretos</text><text x="105" y="262" fill="#94a3b8" font-size="11">«infraestructura»</text><text x="300" y="246" fill="#fbbf24" font-size="11">hay pruebas en la tesis</text><text x="300" y="276" fill="#e2e8f0" font-size="12" font-weight="600">2 h 33 min</text><text x="495" y="243" fill="#e2e8f0">la capa abstracta</text><text x="495" y="262" fill="#94a3b8" font-size="11">su primera parte</text></g>
</svg>
<figcaption>14 de diciembre, un solo día. Los tiempos van desde mi mensaje hasta el merge. Subir fue rápido las tres veces. Lo que faltaba era la decisión de subir.</figcaption>
</figure>

La tercera es la más reveladora. El agente había dejado fuera de alcance las categorías del paper porque eran «infraestructura, no contenido». Le recordé que mi tesis tiene demostraciones en esa parte. Lo comprobó y me respondió que la capa abstracta no estaba hecha: «Lo que está formalizado son sus casos concretos».

**La versión general, además, era mejor.** Las demostraciones para dos y tres entradas habían necesitado una hipótesis adicional sobre los datos. Ese mismo día, esos resultados se volvieron a obtener como casos particulares del general, y la hipótesis desapareció. Los casos pequeños arrastraban una condición que venía de cómo se habían demostrado, y desde dentro de ellos no se podía ver.

En defensa del agente, empezar por casos pequeños es lo que hace un matemático, y me dijo con claridad lo que faltaba. También abstrae bien sin mí: el día anterior, Claude había propuesto una única noción de grado que servía a la vez para los dos contextos del paper, y hoy la usan 205 ficheros. La capacidad estaba. Le faltaba un motivo para pensar que tres no bastaba.

## Pasarse de abstracto también falla

Si los modelos simplemente volvieran a lo específico, el remedio sería empujarlos hacia arriba. Pero también fallan en la otra dirección.

Codex revisaba cada tanda comparando lo que había construido Claude con lo que dice el paper. En una de esas revisiones miró la definición de una aplicación entre dos estructuras. Las ecuaciones estaban bien. Entonces probó con una función que eleva al cuadrado, y la definición la aceptó. Esas aplicaciones tienen que respetar la suma, y elevar al cuadrado no lo hace: (1 + 1)² es 4 y 1² + 1² es 2. La definición comprobaba las fórmulas y se olvidaba de exigir que la función fuera de la clase adecuada.

<figure class="lvl-fig">
<svg viewBox="0 0 600 262" role="img" aria-label="Tres paneles con el mismo círculo discontinuo, el concepto que se quiere. Demasiado específico: lo construido es un círculo pequeño dentro, que cubre 1, 2 y 3 y deja fuera el 4. Nivel adecuado: los dos coinciden. Demasiado permisivo: lo construido es mayor que el concepto y deja entrar x al cuadrado.">
  <text x="102" y="22" text-anchor="middle" fill="#e2e8f0" font-size="13" font-weight="600">Demasiado específico</text>
  <circle cx="102" cy="122" r="32" fill="#64748b" fill-opacity="0.22" stroke="#64748b" stroke-width="1.5"/>
  <circle cx="102" cy="122" r="58" fill="none" stroke="#e2e8f0" stroke-width="1.5" stroke-dasharray="5 4"/>
  <text x="102" y="228" text-anchor="middle" fill="#94a3b8" font-size="11">es cierto, pero deja fuera</text><text x="102" y="244" text-anchor="middle" fill="#94a3b8" font-size="11">casos que querías</text>
  <text x="300" y="22" text-anchor="middle" fill="#e2e8f0" font-size="13" font-weight="600">El nivel adecuado</text>
  <circle cx="300" cy="122" r="58" fill="#2dd4bf" fill-opacity="0.22" stroke="#2dd4bf" stroke-width="1.5"/>
  <circle cx="300" cy="122" r="58" fill="none" stroke="#e2e8f0" stroke-width="1.5" stroke-dasharray="5 4"/>
  <text x="300" y="228" text-anchor="middle" fill="#94a3b8" font-size="11">lo construido es</text><text x="300" y="244" text-anchor="middle" fill="#94a3b8" font-size="11">lo que querías decir</text>
  <text x="498" y="22" text-anchor="middle" fill="#e2e8f0" font-size="13" font-weight="600">Demasiado permisivo</text>
  <circle cx="498" cy="122" r="82" fill="#f59e0b" fill-opacity="0.22" stroke="#f59e0b" stroke-width="1.5"/>
  <circle cx="498" cy="122" r="58" fill="none" stroke="#e2e8f0" stroke-width="1.5" stroke-dasharray="5 4"/>
  <text x="498" y="228" text-anchor="middle" fill="#94a3b8" font-size="11">lo cubre todo y deja entrar</text><text x="498" y="244" text-anchor="middle" fill="#94a3b8" font-size="11">lo que no debería pasar</text>
  <text x="102" y="126" text-anchor="middle" fill="#e2e8f0" font-size="12">1, 2, 3</text><circle cx="98" cy="77" r="3" fill="#fbbf24"/><text x="105" y="82" fill="#fbbf24" font-size="12">4</text>
  <text x="300" y="126" text-anchor="middle" fill="#e2e8f0" font-size="12">1, 2, 3, 4…</text><text x="498" y="126" text-anchor="middle" fill="#e2e8f0" font-size="12">2x, 3x…</text><circle cx="548" cy="72" r="3" fill="#fbbf24"/><text x="538" y="68" text-anchor="middle" fill="#fbbf24" font-size="12">x²</text>
</svg>
<figcaption>Discontinuo: el concepto que quieres. Relleno: lo que se construye. Más abstracto no es mejor sin más, y solo distingues los paneles si sabes dónde está la línea discontinua.</figcaption>
</figure>

Cualquier programador lo conoce: es el tipo que acepta cualquier función, o la interfaz tan genérica que ya no promete nada. **Parece abstracción, pero ha olvidado una diferencia que importaba.**

## Cuando no hay con qué comparar

En la formalización había un texto con el que comparar. En la ontología no lo hay, y ahí el modelo falla en las dos direcciones.

Al principio discutía qué significaría que un agente eligiera este universo y no otro. Yo sostenía que todo lo que el agente dejara sin decidir quedaría al azar, y como ejemplo de algo que podría querer mencioné un universo con agentes autónomos. El modelo tomó el ejemplo por el tema y puso ahí el azar: el agente quiere que haya agentes autónomos, y luego aparecen con cierta probabilidad. Hasta escribió 0,4, un número inventado como ilustración. Tuve que decirle que «solo era un ejemplo». Muchos universos podrían contener agentes autónomos, y el azar al que me refería era cuál de ellos te toca. Mi pregunta estaba un nivel por encima: ¿cuál es el conjunto mínimo de propiedades que distingue un universo de todos los demás? Entonces respondió en ese nivel y fue más lejos que yo, separando tres cosas que se podrían elegir: una historia completa, las leyes que la generan o un principio que esas leyes deban cumplir.

Otras veces sube demasiado. Me ha ofrecido un término técnico como si fuera una explicación, y he tenido que preguntarle qué significa en palabras corrientes. También ha convertido una hipótesis mía tentativa en una afirmación universal para después refutarla.

Y a veces detecta el resbalón por sí mismo. Habíamos escrito que todo lo concreto depende *necesariamente* de un fundamento. En una revisión posterior, el modelo señaló que nuestras razones solo cubrían lo que existe de hecho, y que «no lo hay» no es lo mismo que «no podría haberlo». Es una distinción de niveles tan limpia como la que podría pedirle a cualquiera.

## De dónde sale el nivel

Juntos, estos casos me sugieren otra lectura del post. **El nivel adecuado no es una propiedad del texto o del código que el modelo tiene delante. Sale de para qué es la cosa.** «Hasta tres entradas» es un resultado excelente si quieres probar una idea, e incompleto si quieres formalizar un paper que dice «cualquier número».

Eso explica por qué un segundo modelo ayudó tanto con las matemáticas. Codex vio, por ejemplo, que un resultado estaba demostrado de una forma que solo servía para los números enteros, cuando el paper admite números más generales. No le hacía falta abstraer mejor que Claude: tenía el paper al lado del código y el encargo de compararlos. Con una referencia, un modelo detecta muy bien un nivel equivocado.

En filosofía, la referencia era yo. Y en un producto como el de Heinonen, sospecho que está en la cabeza de quien conoce a los clientes, que es justo donde el modelo no puede mirar.

A las personas tampoco nos resulta fácil. Según [la biblioteca sobre la que construimos](https://github.com/landonfox00/lean-operads), cinco intentos anteriores de añadir estas mismas estructuras a la biblioteca matemática principal de Lean se cerraron, y sus responsables avisaron de que sería difícil hacerlas funcionar «con la generalidad adecuada». Son expertos, y hablan de elegir el nivel.

## Lo que hago ahora

- **Digo para qué es antes de decir qué construir.** «Formaliza este resultado» admite tres entradas. «Formalízalo como lo enuncia el paper, porque otros van a construir encima» no.
- **Cuando un agente dice que ya basta, le pregunto qué ha dejado fuera** y cuánto costaría de verdad la versión general. Aquel día ocupó más o menos el mismo código que los casos pequeños.
- **Pido dos pruebas para cada abstracción:** un caso nuevo que tenga que encajar sin tocarla y uno incorrecto que tenga que rechazar. Un comentario en el post de Heinonen propone la primera: inventar un segundo cliente cuyo proceso no comparta ninguna etapa con el tuyo y ver si hay que cambiar el núcleo.
- **Etiqueto mis ejemplos.** «Esto es un ejemplo, la pregunta es la otra» ahorra una ronda entera.
- **Le doy a un segundo modelo la referencia y el resultado**, y le pregunto si están en el mismo nivel, no si el resultado es correcto.

No sé si los humanos seguiremos siendo los que mejor abstraen. En mis sesiones, el modelo subió en cuanto alguien señaló hacia arriba, y alguna vez subió solo. Lo que puse yo era menos que abstraer, y creo que más difícil de sustituir: saber por qué tres no bastaba.

---

*Son dos proyectos míos y unos episodios que he elegido al releer las sesiones, no una medición: muestran que estos fallos ocurren, no con qué frecuencia. Participaron varios modelos: Claude en la formalización, GPT-6.3 Astra (a través de Codex) como revisor, y ChatGPT, Codex y Claude en distintos momentos de la ontología.*
