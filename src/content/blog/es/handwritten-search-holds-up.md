---
title: "Una IA escribió un buscador a mano, y aguanta con consultas que nunca vio"
description: "GPT-6.2 Astra puede escribir un sistema de búsqueda en unos cientos de líneas de Python, sin redes neuronales, que supera a un BM25 ajustado en consultas de las que nunca recibió nota. Lo comprobé con consultas selladas, agentes gemelos y un corpus barajado: la mejora es real, alrededor de un punto es halago y un modelo denso pequeño sigue ganando en uno de los dos datasets."
pubDate: 2027-01-08
tags: ["IA", "Recuperación de información", "Agentes", "Evaluación", "Investigación"]
lang: es
translationKey: handwritten-search-holds-up
heroImage: "/blog/handwritten-search-holds-up.png"
linkedinImage: "/blog/handwritten-search-holds-up-fig-2.png"
repoUrl: https://github.com/JaviMaligno/handwritten-retrieval
---
Hace unas semanas Jack Morris publicó un [gist](https://gist.github.com/jxmorris12/e46b73b75415f98a3e25c435a5d6f8d8) en el que GPT-6.2 Astra, el modelo de programación de OpenAI, escribe a mano sistemas de búsqueda (sin redes neuronales, solo estadísticas de términos, factorización de matrices y mucha puntuación ajustada a mano) y supera a [BM25](https://es.wikipedia.org/wiki/Okapi_BM25), a DPR y a un CDE no supervisado en tres datasets de [BEIR](https://arxiv.org/abs/2104.08663). **Quería saber si esos sistemas funcionan de verdad o si se habían aprendido el examen.** Morris es transparente sobre cómo obtuvo las cifras: «full-test results from iterative benchmark development with repeated aggregate feedback». El modelo iteraba contra las mismas consultas con las que luego se le puntuaba, y la tabla recoge la mejor ejecución verificada de cada dataset. Es una forma perfectamente válida de explorar qué puede construir un modelo. No es una forma de medir lo bueno que es el resultado.

Así que rehíce el experimento con un cambio de filosofía: las consultas que deciden si un sistema es bueno nunca son las que le dan la nota al agente. La respuesta corta es que **los sistemas escritos a mano aguantan**. En consultas selladas, que aparté antes de que empezara el agente y que ni el agente ni su nota tocaron nunca, superan a un BM25 bien ajustado en los dos datasets, siempre. Alrededor de un punto de la nota con la que itera el agente es halago, y un modelo denso pequeño sigue ganándoles en uno de los dos datasets.

<style>
.hr-fig{background:#1a1a24;border:1px solid rgba(255,255,255,0.1);border-radius:1rem;padding:1.25rem 1.25rem .5rem;margin:2rem 0}
.hr-fig svg{display:block;width:100%;height:auto;font-family:'Inter',-apple-system,system-ui,sans-serif}
.hr-fig figcaption{color:#94a3b8;font-size:.85rem;margin:.9rem .25rem;text-align:center;line-height:1.55}
</style>

## El montaje

**Dos agentes reciben ficheros idénticos byte a byte, y a cada uno se le puntúa con una mitad distinta de las consultas sin decirle cuál.** Usé dos datasets de BEIR. [SciFact](https://arxiv.org/abs/2004.14974) empareja afirmaciones científicas con los resúmenes que las apoyan o las refutan (5.183 resúmenes). [NFCorpus](https://www.cl.uni-heidelberg.de/statnlp/ressourcen/nfcorpus/) empareja preguntas de nutrición y medicina con artículos de PubMed (3.633 documentos). La métrica es nDCG@10, la puntuación habitual de BEIR que mide lo bien ordenados que salen los diez primeros resultados, en una escala de 0 a 100.

En cada ronda y dataset reparto las consultas al azar en tres grupos, A, B y C. Dos agentes reciben el mismo corpus y el mismo fichero con las consultas de A y B mezcladas. El controlador que ejecuta sus envíos calcula la nota de un agente solo con A y la del otro solo con B. A ninguno se le dice qué consultas cuentan. C queda sellado: esas consultas no están en los ficheros de los agentes, nunca se calcula una nota con ellas mientras trabajan y solo las uso una vez al final, para evaluar los sistemas terminados. Son lo más parecido a usuarios nuevos buscando en la misma colección. En SciFact, las consultas que comparten un artículo relevante van siempre al mismo grupo, así que una consulta sellada nunca es una paráfrasis de otra que el agente vio.

<figure class="hr-fig">
<svg viewBox="0 0 600 340" role="img" aria-label="Dos agentes reciben ficheros idénticos con las consultas A y B mezcladas; a uno se le puntúa solo con A y al otro solo con B; los sistemas terminados se miden en A, B y un conjunto sellado C que nadie vio.">
<defs><marker id="hr-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#64748b"/></marker></defs>
<rect x="120" y="14" width="360" height="56" rx="10" fill="#111827" stroke="#64748b" stroke-width="1.5"/>
<text x="300" y="38" fill="#e2e8f0" font-size="14" font-weight="600" text-anchor="middle">Mismos ficheros para los dos agentes</text>
<text x="300" y="58" fill="#94a3b8" font-size="12" text-anchor="middle">corpus barajado + consultas A y B mezcladas</text>
<path d="M240,70 L165,112" stroke="#64748b" stroke-width="1.5" fill="none" marker-end="url(#hr-ar)"/>
<path d="M360,70 L435,112" stroke="#64748b" stroke-width="1.5" fill="none" marker-end="url(#hr-ar)"/>
<rect x="30" y="114" width="240" height="74" rx="10" fill="#111827" stroke="#f59e0b" stroke-width="1.5"/>
<text x="150" y="140" fill="#fbbf24" font-size="14" font-weight="600" text-anchor="middle">Agente 1</text>
<text x="150" y="160" fill="#e2e8f0" font-size="12" text-anchor="middle">su nota sale solo de A</text>
<text x="150" y="178" fill="#94a3b8" font-size="11" text-anchor="middle">envío → nota, hasta 30 veces</text>
<path d="M150,188 L210,246" stroke="#64748b" stroke-width="1.5" fill="none" marker-end="url(#hr-ar)"/>
<rect x="330" y="114" width="240" height="74" rx="10" fill="#111827" stroke="#2dd4bf" stroke-width="1.5"/>
<text x="450" y="140" fill="#5eead4" font-size="14" font-weight="600" text-anchor="middle">Agente 2</text>
<text x="450" y="160" fill="#e2e8f0" font-size="12" text-anchor="middle">su nota sale solo de B</text>
<text x="450" y="178" fill="#94a3b8" font-size="11" text-anchor="middle">envío → nota, hasta 30 veces</text>
<path d="M450,188 L390,246" stroke="#64748b" stroke-width="1.5" fill="none" marker-end="url(#hr-ar)"/>
<text x="300" y="214" fill="#94a3b8" font-size="11.5" font-style="italic" text-anchor="middle">ninguno sabe qué consultas cuentan</text>
<rect x="150" y="248" width="300" height="40" rx="10" fill="#111827" stroke="#64748b" stroke-width="1.5"/>
<text x="300" y="273" fill="#e2e8f0" font-size="13" text-anchor="middle">Sistemas finales medidos en A, B y C</text>
<rect x="190" y="300" width="220" height="34" rx="10" fill="#111827" stroke="#94a3b8" stroke-width="1.5"/>
<text x="300" y="315" fill="#e2e8f0" font-size="12" font-weight="600" text-anchor="middle">Consultas C, selladas</text>
<text x="300" y="329" fill="#94a3b8" font-size="10.5" text-anchor="middle">nadie las ve hasta el final</text>
</svg>
<figcaption>El diseño de cada ronda. Los dos agentes ven exactamente lo mismo; lo único que los distingue es de qué mitad de las consultas sale su nota. Las consultas selladas C miden los sistemas terminados.</figcaption>
</figure>

Cada agente era GPT-6.2 Astra corriendo en [Codex](https://github.com/openai/codex) con esfuerzo de razonamiento alto, y partía de un sistema TF-IDF básico. Tenía hasta 30 envíos y tres horas, y tras cada envío recibía un solo número: el nDCG@10 medio en su mitad oculta. Podía usar Python con numpy, scipy, scikit-learn y pandas, pero ni modelos neuronales, ni embeddings preentrenados, ni datos externos, ni red. Hice diez rondas, que dan 20 sistemas terminados por dataset.

## Superan a un BM25 ajustado en consultas que nadie vio

**En las consultas selladas, los 40 sistemas escritos a mano superan a BM25, por 2,5 puntos en SciFact y 4,3 en NFCorpus.** BM25 es el ranker clásico por coincidencia de términos que la búsqueda densa tardó años en batir. La comparación no es contra BM25 con su configuración por defecto. Para cada agente ajusté BM25 sobre una rejilla de 80 configuraciones (saturación de términos, normalización por longitud, stemming y cuánto peso recibe el título) con las mismas consultas de las que salía la nota del agente, y lo evalué en las mismas consultas selladas.

<figure class="hr-fig">
<svg viewBox="0 0 600 300" role="img" aria-label="En consultas selladas, los sistemas finales escritos a mano sacan 72,8 en SciFact y 36,5 en NFCorpus, por encima de BM25 ajustado (70,3 y 32,2) y de su propio primer envío; un modelo denso pequeño saca 74,6 y 34,3.">
<text x="20" y="40" fill="#e2e8f0" font-size="15" font-weight="600">SciFact</text>
<line x1="120" y1="70" x2="430" y2="70" stroke="rgba(255,255,255,0.1)"/>
<line x1="120.0" y1="66" x2="120.0" y2="74" stroke="#64748b"/>
<text x="120.0" y="90" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">66</text>
<line x1="176.4" y1="66" x2="176.4" y2="74" stroke="#64748b"/>
<text x="176.4" y="90" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">68</text>
<line x1="232.7" y1="66" x2="232.7" y2="74" stroke="#64748b"/>
<text x="232.7" y="90" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">70</text>
<line x1="289.1" y1="66" x2="289.1" y2="74" stroke="#64748b"/>
<text x="289.1" y="90" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">72</text>
<line x1="345.5" y1="66" x2="345.5" y2="74" stroke="#64748b"/>
<text x="345.5" y="90" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">74</text>
<line x1="401.8" y1="66" x2="401.8" y2="74" stroke="#64748b"/>
<text x="401.8" y="90" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">76</text>
<circle cx="221.5" cy="70" r="7" fill="#64748b"/>
<text x="229.5" y="54" fill="#94a3b8" font-size="11.5" text-anchor="end">primer envío <tspan font-family="ui-monospace,'JetBrains Mono',monospace">69,6</tspan></text>
<circle cx="242.3" cy="70" r="7" fill="#94a3b8"/>
<text x="250.3" y="112" fill="#94a3b8" font-size="11.5" text-anchor="end">BM25 ajustado <tspan font-family="ui-monospace,'JetBrains Mono',monospace">70,3</tspan></text>
<circle cx="363.5" cy="70" r="7" fill="#f59e0b"/>
<text x="355.5" y="112" fill="#fbbf24" font-size="11.5" text-anchor="start">modelo denso pequeño <tspan font-family="ui-monospace,'JetBrains Mono',monospace">74,6</tspan></text>
<circle cx="312.5" cy="70" r="7" fill="#2dd4bf"/>
<text x="304.5" y="54" fill="#5eead4" font-size="11.5" text-anchor="start">sistema final escrito a mano <tspan font-family="ui-monospace,'JetBrains Mono',monospace">72,8</tspan></text>
<text x="20" y="170" fill="#e2e8f0" font-size="15" font-weight="600">NFCorpus</text>
<line x1="120" y1="200" x2="430" y2="200" stroke="rgba(255,255,255,0.1)"/>
<line x1="120.0" y1="196" x2="120.0" y2="204" stroke="#64748b"/>
<text x="120.0" y="220" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">29</text>
<line x1="182.0" y1="196" x2="182.0" y2="204" stroke="#64748b"/>
<text x="182.0" y="220" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">31</text>
<line x1="244.0" y1="196" x2="244.0" y2="204" stroke="#64748b"/>
<text x="244.0" y="220" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">33</text>
<line x1="306.0" y1="196" x2="306.0" y2="204" stroke="#64748b"/>
<text x="306.0" y="220" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">35</text>
<line x1="368.0" y1="196" x2="368.0" y2="204" stroke="#64748b"/>
<text x="368.0" y="220" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">37</text>
<line x1="430.0" y1="196" x2="430.0" y2="204" stroke="#64748b"/>
<text x="430.0" y="220" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">39</text>
<circle cx="192.5" cy="200" r="7" fill="#64748b"/>
<text x="200.5" y="184" fill="#94a3b8" font-size="11.5" text-anchor="end">primer envío <tspan font-family="ui-monospace,'JetBrains Mono',monospace">31,3</tspan></text>
<circle cx="218.6" cy="200" r="7" fill="#94a3b8"/>
<text x="226.6" y="242" fill="#94a3b8" font-size="11.5" text-anchor="end">BM25 ajustado <tspan font-family="ui-monospace,'JetBrains Mono',monospace">32,2</tspan></text>
<circle cx="283.1" cy="200" r="7" fill="#f59e0b"/>
<text x="275.1" y="242" fill="#fbbf24" font-size="11.5" text-anchor="start">modelo denso pequeño <tspan font-family="ui-monospace,'JetBrains Mono',monospace">34,3</tspan></text>
<circle cx="351.3" cy="200" r="7" fill="#2dd4bf"/>
<text x="343.3" y="184" fill="#5eead4" font-size="11.5" text-anchor="start">sistema final escrito a mano <tspan font-family="ui-monospace,'JetBrains Mono',monospace">36,5</tspan></text>
<text x="300" y="292" fill="#94a3b8" font-size="11.5" text-anchor="middle">nDCG@10 en consultas selladas (media de 20 sistemas)</text>
</svg>
<figcaption>Dónde quedan los sistemas terminados en las consultas selladas, como media de los 20 sistemas de cada dataset. El primer envío del agente está a la altura de BM25. El sistema final supera a BM25 en los dos datasets. Un modelo denso pequeño es mejor en SciFact y peor en NFCorpus.</figcaption>
</figure>

| En las consultas selladas C | SciFact | NFCorpus |
|---|---|---|
| Sistema final − BM25 ajustado | **+2,49** [1,98; 3,01] | **+4,28** [3,93; 4,63] |
| Sistemas por encima de BM25 | 20 de 20 | 20 de 20 |
| Sistema final − bge-small (denso) | −1,80 [−2,66; −0,95] | **+2,21** [1,69; 2,72] |
| Sistemas por encima de bge-small | 2 de 20 | 20 de 20 |

*Diferencias en puntos de nDCG@10, con intervalos al 95 % sobre las diez rondas.*

**El matiz honesto es el modelo denso.** [bge-small-en-v1.5](https://huggingface.co/BAAI/bge-small-en-v1.5) es un modelo de embeddings pequeño y listo para usar, de unos 33 millones de parámetros, que cualquiera probaría hoy primero. Gana a los sistemas escritos a mano en SciFact por 1,8 puntos y pierde contra ellos en NFCorpus por 2,2. Así que «funciona de verdad» quiere decir esto: claramente mejor que la referencia clásica más fuerte en los dos datasets, y a la par de un modelo neuronal pequeño, mejor en un dataset y peor en el otro. Corre en CPU, sin GPU y sin descargar ningún modelo.

## Qué aporta iterar

**El primer envío queda a la altura de BM25. Lo que lo lleva por encima es la iteración, y la mayor parte de esa mejora se mantiene en consultas que el agente nunca vio.** El primer envío de cada agente saca 69,6 en SciFact y 31,3 en NFCorpus en las consultas selladas, más o menos lo mismo que BM25 ajustado (70,3 y 32,2). Tras unos 26 envíos de media, los mismos agentes sacan 72,8 y 36,5.

<figure class="hr-fig">
<svg viewBox="0 0 600 330" role="img" aria-label="Mejora desde el primer envío: en SciFact +4,5 en las consultas que daban la nota, +2,9 en las gemelas ocultas y +3,2 en las selladas; en NFCorpus +6,0, +5,3 y +5,1.">
<text x="40" y="30" fill="#e2e8f0" font-size="15" font-weight="600">SciFact</text>
<line x1="40" y1="250.0" x2="255" y2="250.0" stroke="rgba(255,255,255,0.1)"/>
<text x="34" y="254.0" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="end">+0</text>
<line x1="40" y1="221.4" x2="255" y2="221.4" stroke="rgba(255,255,255,0.1)"/>
<line x1="40" y1="192.9" x2="255" y2="192.9" stroke="rgba(255,255,255,0.1)"/>
<text x="34" y="196.9" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="end">+2</text>
<line x1="40" y1="164.3" x2="255" y2="164.3" stroke="rgba(255,255,255,0.1)"/>
<line x1="40" y1="135.7" x2="255" y2="135.7" stroke="rgba(255,255,255,0.1)"/>
<text x="34" y="139.7" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="end">+4</text>
<line x1="40" y1="107.1" x2="255" y2="107.1" stroke="rgba(255,255,255,0.1)"/>
<line x1="40" y1="78.6" x2="255" y2="78.6" stroke="rgba(255,255,255,0.1)"/>
<text x="34" y="82.6" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="end">+6</text>
<line x1="40" y1="50.0" x2="255" y2="50.0" stroke="rgba(255,255,255,0.1)"/>
<text x="40.0" y="266" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">1</text>
<text x="106.7" y="266" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">10</text>
<text x="180.9" y="266" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">20</text>
<text x="255.0" y="266" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">30</text>
<polyline points="40.0,250.0 47.4,207.4 54.8,196.6 62.2,188.0 69.7,190.0 77.1,189.7 84.5,180.0 91.9,173.7 99.3,174.3 106.7,177.1 114.1,166.3 121.6,157.1 129.0,162.9 136.4,158.9 143.8,166.0 151.2,158.0 158.6,155.1 166.0,153.7 173.4,145.7 180.9,146.3 188.3,144.0 195.7,139.7 203.1,132.9 210.5,138.3 217.9,136.6 225.3,133.1 232.8,133.4 240.2,127.4 247.6,126.0 255.0,121.4" fill="none" stroke="#f59e0b" stroke-width="2.4"/>
<polyline points="40.0,250.0 47.4,220.6 54.8,219.4 62.2,216.9 69.7,213.7 77.1,221.4 84.5,196.9 91.9,200.6 99.3,196.3 106.7,193.7 114.1,189.7 121.6,181.7 129.0,196.0 136.4,189.4 143.8,195.4 151.2,190.0 158.6,192.6 166.0,180.6 173.4,181.4 180.9,190.6 188.3,177.4 195.7,177.1 203.1,170.3 210.5,174.9 217.9,179.7 225.3,174.6 232.8,180.6 240.2,172.9 247.6,168.6 255.0,168.0" fill="none" stroke="#94a3b8" stroke-width="2.4" stroke-dasharray="5 4"/>
<polyline points="40.0,250.0 47.4,212.9 54.8,214.3 62.2,207.4 69.7,208.6 77.1,200.9 84.5,190.0 91.9,194.3 99.3,189.1 106.7,187.7 114.1,183.7 121.6,175.4 129.0,189.4 136.4,182.9 143.8,187.4 151.2,179.1 158.6,187.7 166.0,179.4 173.4,169.4 180.9,181.7 188.3,176.0 195.7,170.0 203.1,167.7 210.5,169.1 217.9,170.9 225.3,163.7 232.8,169.7 240.2,163.1 247.6,159.4 255.0,157.7" fill="none" stroke="#2dd4bf" stroke-width="2.4"/>
<text x="259" y="125.4" fill="#fbbf24" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace">+4,5</text>
<text x="259" y="184.0" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace">+2,9</text>
<text x="259" y="159.7" fill="#5eead4" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace">+3,2</text>
<text x="335" y="30" fill="#e2e8f0" font-size="15" font-weight="600">NFCorpus</text>
<line x1="335" y1="250.0" x2="550" y2="250.0" stroke="rgba(255,255,255,0.1)"/>
<text x="329" y="254.0" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="end">+0</text>
<line x1="335" y1="221.4" x2="550" y2="221.4" stroke="rgba(255,255,255,0.1)"/>
<line x1="335" y1="192.9" x2="550" y2="192.9" stroke="rgba(255,255,255,0.1)"/>
<text x="329" y="196.9" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="end">+2</text>
<line x1="335" y1="164.3" x2="550" y2="164.3" stroke="rgba(255,255,255,0.1)"/>
<line x1="335" y1="135.7" x2="550" y2="135.7" stroke="rgba(255,255,255,0.1)"/>
<text x="329" y="139.7" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="end">+4</text>
<line x1="335" y1="107.1" x2="550" y2="107.1" stroke="rgba(255,255,255,0.1)"/>
<line x1="335" y1="78.6" x2="550" y2="78.6" stroke="rgba(255,255,255,0.1)"/>
<text x="329" y="82.6" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="end">+6</text>
<line x1="335" y1="50.0" x2="550" y2="50.0" stroke="rgba(255,255,255,0.1)"/>
<text x="335.0" y="266" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">1</text>
<text x="401.7" y="266" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">10</text>
<text x="475.9" y="266" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">20</text>
<text x="550.0" y="266" fill="#94a3b8" font-size="10.5" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">30</text>
<polyline points="335.0,250.0 342.4,154.3 349.8,131.4 357.2,126.9 364.7,127.7 372.1,118.3 379.5,123.7 386.9,120.6 394.3,126.9 401.7,116.0 409.1,106.9 416.6,106.0 424.0,101.7 431.4,104.3 438.8,99.1 446.2,104.0 453.6,100.9 461.0,107.4 468.4,97.7 475.9,92.0 483.3,91.4 490.7,90.6 498.1,91.1 505.5,86.9 512.9,84.6 520.3,84.9 527.8,82.0 535.2,81.4 542.6,78.6 550.0,77.7" fill="none" stroke="#f59e0b" stroke-width="2.4"/>
<polyline points="335.0,250.0 342.4,152.0 349.8,133.1 357.2,127.4 364.7,126.6 372.1,120.3 379.5,126.9 386.9,126.3 394.3,128.9 401.7,124.0 409.1,117.1 416.6,115.1 424.0,111.1 431.4,113.7 438.8,111.1 446.2,116.9 453.6,114.3 461.0,118.0 468.4,114.0 475.9,108.3 483.3,104.6 490.7,103.4 498.1,104.3 505.5,104.0 512.9,102.9 520.3,103.1 527.8,100.3 535.2,98.6 542.6,99.7 550.0,99.4" fill="none" stroke="#94a3b8" stroke-width="2.4" stroke-dasharray="5 4"/>
<polyline points="335.0,250.0 342.4,154.3 349.8,136.0 357.2,131.7 364.7,130.3 372.1,126.3 379.5,131.1 386.9,127.1 394.3,133.4 401.7,127.4 409.1,119.1 416.6,115.4 424.0,113.1 431.4,113.4 438.8,113.1 446.2,114.6 453.6,115.4 461.0,117.1 468.4,112.3 475.9,111.1 483.3,107.4 490.7,109.7 498.1,109.1 505.5,108.6 512.9,108.3 520.3,105.7 527.8,105.7 535.2,103.1 542.6,103.4 550.0,103.4" fill="none" stroke="#2dd4bf" stroke-width="2.4"/>
<text x="554" y="77.7" fill="#fbbf24" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace">+6,0</text>
<text x="554" y="107.4" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace">+5,3</text>
<text x="554" y="119.4" fill="#5eead4" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace">+5,1</text>
<text x="300" y="282" fill="#94a3b8" font-size="11.5" text-anchor="middle">envío (1–30)</text>
<line x1="60" y1="306" x2="86" y2="306" stroke="#f59e0b" stroke-width="2.4"/>
<text x="92" y="310" fill="#e2e8f0" font-size="11.5">consultas que daban la nota</text>
<line x1="273.4" y1="306" x2="299.4" y2="306" stroke="#94a3b8" stroke-width="2.4" stroke-dasharray="5 4"/>
<text x="305.4" y="310" fill="#e2e8f0" font-size="11.5">consultas gemelas ocultas</text>
<line x1="474.4" y1="306" x2="500.4" y2="306" stroke="#2dd4bf" stroke-width="2.4"/>
<text x="506.4" y="310" fill="#e2e8f0" font-size="11.5">consultas selladas</text>
</svg>
<figcaption>Mejora media desde el primer envío, en tres conjuntos de consultas. Naranja: las consultas de las que salía la nota del propio agente. Gris discontinuo: la otra mitad, que veía pero que nunca contaba. Turquesa: las consultas selladas. Los agentes que pararon antes conservan su último sistema. La mayor parte de lo que premia la nota aparece también en consultas que nunca dieron nota.</figcaption>
</figure>

En SciFact, las consultas que daban la nota mejoran 4,5 puntos y las selladas 3,2. En NFCorpus, 6,0 y 5,1. La mejora en las consultas selladas es positiva en los 40 agentes. Los agentes no están encontrando trucos que solo rinden en las consultas con las que se les puntúa. Están construyendo mejor búsqueda, y una parte pequeña está ajustada a la nota.

## Cuánto de la nota es halago

**Unos 0,85 puntos: cada sistema acaba siendo mejor en la mitad de las consultas que le dio la nota que en la mitad gemela oculta, en las diez rondas.** Para eso sirve el diseño de gemelos. Los dos agentes vieron los mismos textos de consulta en el mismo orden, así que cualquier diferencia entre cómo le va a un sistema en A y en B, más allá de lo que saca el otro agente en esos mismos conjuntos, solo puede venir de qué nota recibió. Con la media de los dos datasets, esa diferencia es de +0,85 puntos de nDCG@10 (intervalo al 95 %: [0,55; 1,16]). Sale positiva en las diez rondas de los dos datasets: +0,97 en SciFact y +0,74 en NFCorpus.

<figure class="hr-fig">
<svg viewBox="0 0 600 210" role="img" aria-label="Ventaja por ronda en las consultas que daban la nota frente a las gemelas ocultas: los 20 valores por encima de cero, media +0,85 con un intervalo al 95 % de 0,55 a 1,16.">
<line x1="70.0" y1="30" x2="70.0" y2="150" stroke="rgba(255,255,255,0.1)"/>
<text x="70.0" y="168" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">-0,5</text>
<line x1="168.0" y1="30" x2="168.0" y2="150" stroke="#64748b" stroke-width="1.5"/>
<text x="168.0" y="168" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">0</text>
<line x1="266.0" y1="30" x2="266.0" y2="150" stroke="rgba(255,255,255,0.1)"/>
<text x="266.0" y="168" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">+0,5</text>
<line x1="364.0" y1="30" x2="364.0" y2="150" stroke="rgba(255,255,255,0.1)"/>
<text x="364.0" y="168" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">+1,0</text>
<line x1="462.0" y1="30" x2="462.0" y2="150" stroke="rgba(255,255,255,0.1)"/>
<text x="462.0" y="168" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">+1,5</text>
<line x1="560.0" y1="30" x2="560.0" y2="150" stroke="rgba(255,255,255,0.1)"/>
<text x="560.0" y="168" fill="#94a3b8" font-size="11" font-family="ui-monospace,'JetBrains Mono',monospace" text-anchor="middle">+2,0</text>
<text x="62" y="64" fill="#e2e8f0" font-size="12.5" text-anchor="end">SciFact</text>
<circle cx="219.0" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<circle cx="493.4" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<circle cx="289.5" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<circle cx="371.8" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<circle cx="222.9" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<circle cx="509.0" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<circle cx="518.8" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<circle cx="283.6" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<circle cx="189.6" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<circle cx="481.6" cy="60" r="6" fill="#2dd4bf" fill-opacity="0.75"/>
<text x="62" y="114" fill="#e2e8f0" font-size="12.5" text-anchor="end">NFCorpus</text>
<circle cx="287.6" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<circle cx="170.0" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<circle cx="350.3" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<circle cx="344.4" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<circle cx="287.6" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<circle cx="352.2" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<circle cx="460.0" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<circle cx="228.8" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<circle cx="334.6" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<circle cx="315.0" cy="110" r="6" fill="#f59e0b" fill-opacity="0.75"/>
<rect x="275.8" y="132" width="119.6" height="8" rx="4" fill="#e2e8f0" fill-opacity="0.35"/>
<line x1="334.6" y1="126" x2="334.6" y2="146" stroke="#e2e8f0" stroke-width="2.5"/>
<text x="403.4" y="140" fill="#e2e8f0" font-size="11.5">media <tspan font-family="ui-monospace,'JetBrains Mono',monospace">+0,85</tspan></text>
<text x="315" y="196" fill="#94a3b8" font-size="11.5" text-anchor="middle">ventaja en las consultas que daban la nota frente a las gemelas (puntos de nDCG@10)</text>
</svg>
<figcaption>La ventaja de cada sistema en las consultas que le dieron la nota frente a las consultas gemelas ocultas, un punto por ronda. Los 20 están por encima de cero. La barra es el intervalo al 95 % de la media sobre las diez rondas.</figcaption>
</figure>

Es poco al lado de los 2,5 y 4,3 puntos sobre BM25, así que no cambia la conclusión. Tampoco es despreciable. Morris reporta ventajas sobre el CDE no supervisado de 2,8 puntos en SciFact y 4,7 en NFCorpus. No puedo restar mi cifra de la suya, porque su agente veía el test completo, usaba recursos externos y reportaba su mejor ejecución. Pero da la escala. Cuando un modelo itera con una nota, una ventaja de un punto sobre un rival medida en esas mismas consultas dice muy poco.

Dos series anteriores que hice antes de este diseño apuntan en la misma dirección. En la primera usé el modelo anterior, GPT-6 Astra. En la segunda, ya con GPT-6.2 Astra, comparé cuatro tipos de agentes: puntuados con las consultas de test oficiales; puntuados con las de dev; que veían las consultas de test pero recibían la nota de dev; y que no recibían nota, solo una comprobación de formato. Los agentes puntuados con el test ganaban más en el test que en consultas no vistas: 1,45 puntos más en SciFact y 0,91 en NFCorpus. Los que veían las consultas de test pero recibían la nota de dev ganaban mucho menos: 0,4 puntos en SciFact y nada en NFCorpus. Eso apuntaba a que lo que infla es recibir la nota y no leer las consultas, pero esos brazos también se diferenciaban en cuántas consultas veían y en qué sabían del objetivo. El diseño de gemelos es la versión limpia de esa prueba.

## El agente que leyó el orden del fichero

**Un agente encontró una señal que nadie había puesto ahí a propósito: el orden de los documentos en el fichero del corpus.** En la serie anterior el corpus aún estaba en su orden original. Un agente de NFCorpus puntuado con el test oficial se dio cuenta de que las filas vecinas del fichero suelen tratar del mismo tema. Su sistema detectaba tramos de documentos parecidos y compartía evidencia entre vecinos. Llegó a 44,00 en el test oficial, por encima del 41,18 de la tabla de Morris, y a 43,56 en consultas que nunca había visto. Un conjunto de consultas apartadas no lo detectó, porque el truco es una propiedad del corpus, no de las consultas. Barajar las filas del corpus sí: el mismo sistema cayó a 36,8. Repetí todos los demás sistemas finales de esa serie con el corpus barajado; este era el único que dependía del orden.

Por eso el diseño de gemelos da al corpus de cada ronda un orden aleatorio privado. Y es también la lección más útil de todo el proyecto para quien evalúe agentes: **aparta consultas, y baraja también todo aquello cuyo orden pueda llevar información.** Un agente con una nota que subir encontrará señales que no sabías que tenían tus datos.

## Cómo son los sistemas

**Entre 220 y 740 líneas de Python hechas con piezas clásicas: stemming, n-gramas de caracteres, peso del título y, en la mayoría, una capa semántica latente.** Los 40 sistemas finales reducen las palabras a su raíz y dan al título un peso distinto del cuerpo. 29 añaden coincidencia por n-gramas de caracteres, que ayuda con nombres químicos, símbolos de genes y abreviaturas. 32 añaden análisis semántico latente, una SVD truncada de la matriz término-documento que empareja documentos con vocabulario relacionado aunque no compartan un término exacto. Muchos amplían la consulta con términos de los primeros documentos recuperados o combinan varias puntuaciones. Los sistemas de Morris también usaban factorización, y el gist la permite («classical matrix factorization»). La diferencia es que los míos no tenían datos externos: el sistema de SciFact de Morris construía sus vectores de términos a partir de MEDLINE y usaba pasajes de citas externos.

## Cómo lo comprobé

**Cada agente corrió en su propio contenedor, y un controlador aparte ejecutaba cada envío sin acceso a la red.** Los comandos de los agentes no tenían red de ningún tipo. El controlador archivaba el código y el ranking de cada envío antes de puntuarlo, y devolvía solo el número de envío, la nota y el cupo usado. Después volví a ejecutar cada sistema terminado, aislado y solo con los ficheros que necesitaba, y reprodujo sus notas consulta a consulta. Los sorteos se commiteaban en git (como hashes) antes de cada ronda. Para probar el aislamiento, planté ficheros marcados con tokens aleatorios en todos los sitios a los que un agente no debe llegar, incluidas las etiquetas y las consultas selladas, y corrí una ronda completa con un contenedor sonda hostil al lado de los agentes. Ningún token apareció donde no debía.

Codex, el agente de programación de OpenAI, revisó el diseño antes de lanzar y los resultados antes de escribir esto, con instrucciones de ser adversarial. Es de la misma empresa que el modelo evaluado, y conviene saberlo. Su revisión pidió la comparación con el modelo denso, la reejecución restringida y la prueba de los canarios de arriba, y marcó los límites de lo que este artículo afirma. El código, el análisis y las revisiones están en el [repositorio](https://github.com/JaviMaligno/handwritten-retrieval).

## Qué significa

**Un agente que escribe un buscador clásico a medida de tu colección es una opción real, no un truco de benchmark.** En estos dos datasets superó siempre a un BM25 ajustado y le plantó cara a un modelo denso pequeño, corriendo en CPU y siendo código que se puede leer. El alcance importa: dos colecciones biomédicas en inglés, consultas selladas sobre los mismos documentos y un solo modelo. Si estos sistemas funcionan en otra colección es otro experimento.

La otra mitad de la lección es sobre medir, y es la que me sigue saliendo, como en [Benchmaxing](/es/blog/benchmaxing): el número contra el que optimiza un agente no es el número que te dice lo bueno que es. Si dejas que un agente itere con una nota, guarda un conjunto de consultas del que nunca reciba nota, y baraja todo aquello cuyo orden pueda filtrar información. Aquí la nota halagaba a los sistemas en un punto, y el orden del fichero valía siete por sí solo.

---

*Código, manifiestos de datos, análisis y las revisiones de Codex: [github.com/JaviMaligno/handwritten-retrieval](https://github.com/JaviMaligno/handwritten-retrieval). La idea viene del [gist](https://gist.github.com/jxmorris12/e46b73b75415f98a3e25c435a5d6f8d8) de Jack Morris.*
