---
title: "Cambiad las cerraduras: las matemáticas detrás del aviso post-cuántico y lo que le toca hacer a Bitcoin"
description: "El 2 de diciembre el gobierno de EE. UU. y ocho tecnológicas pidieron pasar a la criptografía post-cuántica cuanto antes, y Bitcoin cayó cerca de un 10 %. He leído los comunicados y los artículos que hay detrás. La preocupación viene de las matemáticas: cada cerradura de internet es un problema que nadie ha demostrado que sea difícil, y este otoño una máquina encontró una entrada nueva a la más reciente."
pubDate: 2026-12-04
tags: ["IA", "Matemáticas", "Criptografía", "Computación cuántica", "Bitcoin", "Anthropic"]
lang: es
translationKey: post-quantum-warning-mathematics
heroImage: "/blog/post-quantum-warning-mathematics.png"
---

El miércoles 2 de diciembre tres agencias de Estados Unidos publicaron un [comunicado conjunto](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities) sobre criptografía, y a las pocas horas ocho empresas respondieron con [otro](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography), que solo en [la publicación de OpenAI](https://x.com/OpenAI/status/2128337212819357795) se ha visto cuatro millones de veces: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI y Oracle pedían a las organizaciones pasar a la *criptografía post-cuántica*, el cifrado diseñado para resistir a los ordenadores cuánticos, y «acelerar la migración cuanto antes». El jueves por la mañana Bitcoin había perdido cerca de una décima parte de su valor.

Leyendo los titulares uno pensaría que alguien ha encendido un ordenador cuántico, o que una IA ha roto el cifrado. No ha pasado ninguna de las dos cosas. He leído los comunicados, los cuatro artículos que lo desencadenaron y lo que escribieron los criptógrafos que los revisaron, y la historia es más rara y, creo, más interesante. El aviso viene de un trabajo de matemáticas, hecho por una máquina, sobre las cerraduras *nuevas*, las mismas que ahora nos piden instalar más deprisa.

Este artículo explica de dónde viene la preocupación, con las matemáticas contadas en palabras llanas, y después qué supone para Bitcoin, que fue lo que más cayó y es, curiosamente, el único sistema al que esos artículos no tocan.

<style>
.pq-fig{background:#1a1a24;border:1px solid rgba(255,255,255,0.1);border-radius:1rem;padding:1.25rem 1.25rem .5rem;margin:2rem 0}
.pq-fig svg{display:block;width:100%;height:auto;font-family:'Inter',-apple-system,system-ui,sans-serif}
.pq-fig figcaption{color:#94a3b8;font-size:.85rem;margin:.9rem .25rem;text-align:center;line-height:1.55}
@media (max-width:640px){.pq-fig{overflow-x:auto;padding:1rem .75rem .25rem}.pq-fig svg{min-width:540px}}
</style>

## Qué se dijo exactamente

**Pasaron cuatro cosas en diecisiete días, y solo las dos últimas llegaron a las noticias.**

<figure class="pq-fig">
<svg viewBox="0 0 600 130" role="img" aria-label="Cronología de diecisiete días: el 16 de noviembre Anthropic enseña sus resultados sobre retículos a un grupo de criptógrafos; el 30 de noviembre publica cuatro artículos y los revisores publican su valoración; el 2 de diciembre tres agencias de EE. UU. y ocho empresas piden acelerar el paso a la criptografía post-cuántica; el 3 de diciembre Bitcoin cae cerca de un 10 por ciento.">
<line x1="75" y1="60" x2="525" y2="60" stroke="#64748b" stroke-width="2"/>
<circle cx="75" cy="60" r="7" fill="#2dd4bf"/>
<text x="75" y="36" text-anchor="middle" font-size="15" font-weight="700" fill="#5eead4">16 nov</text>
<text x="75" y="92" text-anchor="middle" font-size="12" fill="#e2e8f0">Resultados enseñados</text>
<text x="75" y="110" text-anchor="middle" font-size="12" fill="#94a3b8">a criptógrafos</text>
<circle cx="225" cy="60" r="7" fill="#2dd4bf"/>
<text x="225" y="36" text-anchor="middle" font-size="15" font-weight="700" fill="#5eead4">30 nov</text>
<text x="225" y="92" text-anchor="middle" font-size="12" fill="#e2e8f0">Cuatro artículos</text>
<text x="225" y="110" text-anchor="middle" font-size="12" fill="#94a3b8">revisores: «galáctico»</text>
<circle cx="375" cy="60" r="7" fill="#f59e0b"/>
<text x="375" y="36" text-anchor="middle" font-size="15" font-weight="700" fill="#fbbf24">2 dic</text>
<text x="375" y="92" text-anchor="middle" font-size="12" fill="#e2e8f0">Gobierno y ocho</text>
<text x="375" y="110" text-anchor="middle" font-size="12" fill="#94a3b8">empresas: migrad ya</text>
<circle cx="525" cy="60" r="7" fill="#f59e0b"/>
<text x="525" y="36" text-anchor="middle" font-size="15" font-weight="700" fill="#fbbf24">3 dic</text>
<text x="525" y="92" text-anchor="middle" font-size="12" fill="#e2e8f0">Bitcoin cae</text>
<text x="525" y="110" text-anchor="middle" font-size="12" fill="#94a3b8">cerca de un 10 %</text>
</svg>
<figcaption>Las matemáticas llevaban dos días publicadas cuando salieron los comunicados. El mercado reaccionó a los comunicados.</figcaption>
</figure>

El 16 de noviembre Anthropic enseñó en privado a un grupo de criptógrafos unos resultados sobre *retículos* (*lattices*), las matemáticas que hay debajo de los nuevos estándares de cifrado. El 30 de noviembre [los publicó](https://github.com/anthropics/formal-math/tree/main/lattices): cuatro artículos, con las demostraciones comprobadas por ordenador en [Lean](https://lean-lang.org/), un lenguaje para escribir demostraciones que una máquina puede verificar. El repositorio dice que los resultados «were discovered by an internal research Claude model», es decir, que los descubrió un modelo interno de investigación. Ese mismo día los criptógrafos, que firman como Cryptography Incident Review Group (CIRG), publicaron [su valoración](https://cirg.org/statements/1/).

Dos días después llegó el comunicado del gobierno, firmado por la Oficina del Director Nacional de Ciberseguridad, la Agencia de Seguridad Nacional (NSA) y la agencia de ciberseguridad CISA. Es corto y no nombra ninguna empresa ni ningún artículo. Dice que los modelos de IA más avanzados han demostrado la capacidad de resolver algunos de los problemas más complejos y hasta ahora sin resolver de las matemáticas, que las empresas de IA han comunicado descubrimientos que afectan a la seguridad de parte de la criptografía en uso, y que esos avances no suponen una amenaza inmediata y generalizada para ella. Y a continuación pide a la industria y a la administración que se actualicen sin demora.

Fíjate en el motivo que da. La palabra «cuántico» aparece una sola vez, en el nombre de la transición que el gobierno ya tenía en marcha. La razón que se da para la prisa es que las máquinas ya hacen matemáticas.

## Cada cerradura es un problema de matemáticas que nadie ha resuelto

**El cifrado que protege una transferencia bancaria o un mensaje de chat descansa en un problema que es fácil en un sentido y, hasta donde se sabe, imposible en el otro.**

El ejemplo clásico es la multiplicación. Dame dos números primos de 300 cifras cada uno y los multiplico en un instante. Dame el producto, de 600 cifras, y pídeme los dos primos: el mejor método conocido tardaría más que la edad del universo. Esa diferencia es [RSA](https://es.wikipedia.org/wiki/RSA), de 1977: el producto es la clave pública y los primos son la privada.

El otro pilar son las [curvas elípticas](https://es.wikipedia.org/wiki/Criptograf%C3%ADa_de_curva_el%C3%ADptica). Ahí el sentido fácil es «sal de un punto de una curva y da un número secreto de pasos», y el difícil es «aquí tienes la salida y la llegada: ¿cuántos pasos han sido?». Hace el mismo trabajo que RSA con claves mucho más pequeñas, y por eso protege la mayoría de las conexiones web y todas las transacciones de Bitcoin.

Lo incómodo está en «hasta donde se sabe». **Nadie ha demostrado que factorizar sea difícil**, ni que lo sea contar pasos en una curva. Una demostración así resolvería P frente a NP, la pregunta abierta más famosa de la informática, y no estamos ni cerca. Lo que tenemos es un tipo concreto de evidencia: gente muy buena ha atacado estos problemas durante décadas y no ha podido.

Esa evidencia se puede evaporar. En octubre escribí sobre [la hipótesis del tiempo exponencial](/es/blog/exponential-time-hypothesis-falls), una suposición de 27 años sobre la que se habían construido cientos de resultados y que cayó dos veces en un día ante algoritmos encontrados con IA. La criptografía vive de suposiciones de esa misma clase.

## La primera grieta: un ordenador cuántico, en 1994

**Para RSA y las curvas elípticas la mala noticia tiene treinta años.** En 1994 Peter Shor encontró [un algoritmo](https://es.wikipedia.org/wiki/Algoritmo_de_Shor) que resuelve los dos problemas con rapidez en un ordenador cuántico.

La idea cabe en un párrafo. Toma un número $a$ y mira sus potencias, $a, a^2, a^3, \dots$, quedándote solo con el resto de dividir entre el número $N$ que quieres factorizar. Los restos acaban repitiéndose, en un ciclo. La longitud de ese ciclo delata los factores de $N$. Hallarla con un ordenador corriente es tan difícil como factorizar. Un ordenador cuántico puede poner todas las potencias en superposición a la vez y hacerlas interferir de modo que lo que sobreviva sea la longitud del ciclo, igual que un prisma separa una nota del ruido. Contar pasos en una curva elíptica esconde un ciclo del mismo tipo, así que el mismo algoritmo la rompe.

Ninguna máquina que se haya enseñado puede ejecutar el algoritmo de Shor a los tamaños que importan. Pero un secreto no hace falta leerlo hoy para perderlo: un adversario puede grabar ahora el tráfico cifrado y descifrarlo cuando exista la máquina. Los criptógrafos lo llaman [*harvest now, decrypt later*](https://en.wikipedia.org/wiki/Harvest_now,_decrypt_later), cosechar ahora y descifrar después.

Por eso en 2016 el organismo de estándares de EE. UU., el NIST, abrió un concurso para buscar sustitutos, y en agosto de 2024 publicó tres: [ML-KEM](https://csrc.nist.gov/pubs/fips/203/final) para acordar claves, y [ML-DSA](https://csrc.nist.gov/pubs/fips/204/final) y [SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final) para firmar. Los dos primeros descansan en retículos.

## Las cerraduras nuevas: un secreto escondido bajo el ruido

**El problema de los retículos es álgebra del instituto con un poco de suciedad encima.** Supón que elijo dos números secretos y te doy tres ecuaciones sobre ellos, trabajando con restos módulo 17:

$$2s_1 + 7s_2 = 7 \qquad 5s_1 + s_2 = 3 \qquad 4s_1 + 9s_2 = 6 \pmod{17}$$

Lo resuelves como a los quince años y sale $s_1 = 3$, $s_2 = 5$. Ahora sumo un error pequeño a cada lado derecho, $+1$, $-1$ o $0$, y te doy $8$, $2$ y $6$. Ya nada encaja exactamente. Tienes que encontrar el secreto que *casi* encaja. Con dos incógnitas puedes probarlo todo. Con varios cientos, todos los métodos conocidos tardan un tiempo que crece exponencialmente.

Esto es el [aprendizaje con errores](https://en.wikipedia.org/wiki/Learning_with_errors) (*learning with errors*), que introdujo Oded Regev en 2005. La imagen geométrica explica el nombre de «retículo»: las soluciones exactas forman una rejilla regular de puntos en un espacio de cientos de dimensiones, el dato con ruido es un punto que cae un poco fuera de la rejilla, y la tarea es encontrar el punto de la rejilla más cercano.

<figure class="pq-fig">
<svg viewBox="0 0 600 250" role="img" aria-label="Un retículo en dos dimensiones: una rejilla regular de puntos y un punto objetivo ligeramente fuera de ella. En dos dimensiones el punto de la rejilla más cercano se ve de un vistazo. ML-KEM-768 esconde su secreto igual en 768 dimensiones, donde todos los métodos conocidos tardan un tiempo exponencial.">
<circle cx="24" cy="106" r="3.2" fill="#64748b"/>
<circle cx="34" cy="136" r="3.2" fill="#64748b"/>
<circle cx="44" cy="166" r="3.2" fill="#64748b"/>
<circle cx="54" cy="196" r="3.2" fill="#64748b"/>
<circle cx="38" cy="52" r="3.2" fill="#64748b"/>
<circle cx="48" cy="82" r="3.2" fill="#64748b"/>
<circle cx="58" cy="112" r="3.2" fill="#64748b"/>
<circle cx="68" cy="142" r="3.2" fill="#64748b"/>
<circle cx="78" cy="172" r="3.2" fill="#64748b"/>
<circle cx="88" cy="202" r="3.2" fill="#64748b"/>
<circle cx="72" cy="58" r="3.2" fill="#64748b"/>
<circle cx="82" cy="88" r="3.2" fill="#64748b"/>
<circle cx="92" cy="118" r="3.2" fill="#64748b"/>
<circle cx="102" cy="148" r="3.2" fill="#64748b"/>
<circle cx="112" cy="178" r="3.2" fill="#64748b"/>
<circle cx="122" cy="208" r="3.2" fill="#64748b"/>
<circle cx="106" cy="64" r="3.2" fill="#64748b"/>
<circle cx="116" cy="94" r="3.2" fill="#64748b"/>
<circle cx="126" cy="124" r="3.2" fill="#64748b"/>
<circle cx="136" cy="154" r="3.2" fill="#64748b"/>
<circle cx="146" cy="184" r="3.2" fill="#64748b"/>
<circle cx="156" cy="214" r="3.2" fill="#64748b"/>
<circle cx="140" cy="70" r="3.2" fill="#64748b"/>
<circle cx="150" cy="100" r="3.2" fill="#64748b"/>
<circle cx="160" cy="130" r="3.2" fill="#64748b"/>
<circle cx="170" cy="160" r="5" fill="#2dd4bf"/>
<circle cx="180" cy="190" r="3.2" fill="#64748b"/>
<circle cx="174" cy="76" r="3.2" fill="#64748b"/>
<circle cx="184" cy="106" r="3.2" fill="#64748b"/>
<circle cx="194" cy="136" r="3.2" fill="#64748b"/>
<circle cx="204" cy="166" r="3.2" fill="#64748b"/>
<circle cx="214" cy="196" r="3.2" fill="#64748b"/>
<circle cx="208" cy="82" r="3.2" fill="#64748b"/>
<circle cx="218" cy="112" r="3.2" fill="#64748b"/>
<circle cx="228" cy="142" r="3.2" fill="#64748b"/>
<circle cx="238" cy="172" r="3.2" fill="#64748b"/>
<circle cx="248" cy="202" r="3.2" fill="#64748b"/>
<circle cx="242" cy="88" r="3.2" fill="#64748b"/>
<circle cx="252" cy="118" r="3.2" fill="#64748b"/>
<circle cx="262" cy="148" r="3.2" fill="#64748b"/>
<circle cx="272" cy="178" r="3.2" fill="#64748b"/>
<circle cx="282" cy="208" r="3.2" fill="#64748b"/>
<circle cx="276" cy="94" r="3.2" fill="#64748b"/>
<circle cx="286" cy="124" r="3.2" fill="#64748b"/>
<line x1="180" y1="151" x2="170" y2="160" stroke="#fbbf24" stroke-width="1.5" stroke-dasharray="3 2"/>
<circle cx="180" cy="151" r="4.5" fill="#f59e0b"/>
<text x="189" y="145" font-size="11.5" fill="#fbbf24" stroke="#1a1a24" stroke-width="4" paint-order="stroke">dato con ruido</text>
<text x="160" y="179" text-anchor="end" font-size="11.5" fill="#5eead4" stroke="#1a1a24" stroke-width="4" paint-order="stroke">el secreto</text>
<text x="157" y="28" text-anchor="middle" font-size="14" font-weight="700" fill="#e2e8f0">2 dimensiones</text>
<text x="157" y="238" text-anchor="middle" font-size="12" fill="#94a3b8">el punto más cercano se ve</text>
<line x1="315" y1="40" x2="315" y2="220" stroke="rgba(255,255,255,0.1)" stroke-width="1"/>
<text x="455" y="28" text-anchor="middle" font-size="14" font-weight="700" fill="#e2e8f0">ML-KEM-768</text>
<text x="455" y="104" text-anchor="middle" font-size="30" font-weight="700" fill="#fbbf24">768 dimensiones</text>
<text x="455" y="142" text-anchor="middle" font-size="12.5" fill="#94a3b8">la misma pregunta:</text>
<text x="455" y="162" text-anchor="middle" font-size="12.5" fill="#e2e8f0">¿qué punto de la rejilla está más cerca?</text>
<text x="455" y="238" text-anchor="middle" font-size="12" fill="#94a3b8">mejores métodos conocidos: tiempo exponencial</text>
</svg>
<figcaption>El aprendizaje con errores visto como geometría. Las soluciones exactas forman una rejilla; el dato que te dan es un punto que cae justo fuera.</figcaption>
</figure>

Usados tal cual, estos sistemas necesitan claves de cientos de kilobytes. Así que los estándares añaden estructura. En lugar de números sueltos, cada incógnita es un polinomio de 256 coeficientes, y la aritmética da la vuelta de modo que $x^{256} = -1$. Un puñado de esos polinomios sustituye a una tabla enorme de números, y la clave pública se queda en torno a un kilobyte ([1.184 bytes](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf) en ML-KEM-768). Son los retículos *estructurados* o *de módulos*, y tienen dos diales: el grado $n$ de los polinomios, fijo en 256, y el número $k$ de polinomios, llamado rango, que vale 2, 3 o 4 según el nivel de seguridad.

Estructura es simetría, y la simetría es lo que busca un atacante. Ese ha sido siempre el precio conocido de las claves pequeñas.

## Lo que encontró la máquina

**El primero de los cuatro artículos, [*Galactic quasi-polynomial quantum algorithms for integral and module lattices*](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf), da un algoritmo cuántico que explota justo esa simetría.** Ocupa 283 páginas. Para retículos de módulos de rango pequeño resuelve los problemas difíciles de referencia, incluida la versión del aprendizaje con errores que usan los estándares, en tiempo *casi polinómico*: en palabras de los revisores, unos $n^{\mathrm{poly}(k)\cdot\log n}$ pasos. Hasta ahora, el coste de todos los ataques conocidos crecía exponencialmente con $n$. Como el de Shor, funciona buscando una simetría oculta mediante interferencia cuántica.

Suena al final de la criptografía de retículos. No lo es, y la razón son los dos diales.

<figure class="pq-fig">
<svg viewBox="0 0 600 305" role="img" aria-label="Los dos diales de los estándares de retículos. En horizontal, el grado n de los polinomios: 256, 512, 1024, 2048. En vertical, el rango k: 2, 3, 4. Los tres conjuntos de parámetros de ML-KEM están en una columna en n igual a 256 y solo difieren en el rango. El nuevo ataque cuántico se abarata al crecer n y su coste se dispara al crecer k, así que no alcanza la dirección en la que los estándares se refuerzan.">
<line x1="95" y1="250" x2="560" y2="250" stroke="#64748b" stroke-width="1.5"/>
<line x1="95" y1="250" x2="95" y2="60" stroke="#64748b" stroke-width="1.5"/>
<line x1="150" y1="250" x2="150" y2="255" stroke="#64748b"/>
<text x="150" y="271" text-anchor="middle" font-size="12" fill="#94a3b8">256</text>
<line x1="265" y1="250" x2="265" y2="255" stroke="#64748b"/>
<text x="265" y="271" text-anchor="middle" font-size="12" fill="#94a3b8">512</text>
<line x1="380" y1="250" x2="380" y2="255" stroke="#64748b"/>
<text x="380" y="271" text-anchor="middle" font-size="12" fill="#94a3b8">1024</text>
<line x1="495" y1="250" x2="495" y2="255" stroke="#64748b"/>
<text x="495" y="271" text-anchor="middle" font-size="12" fill="#94a3b8">2048</text>
<line x1="90" y1="215" x2="95" y2="215" stroke="#64748b"/>
<text x="80" y="219" text-anchor="end" font-size="12" fill="#94a3b8">2</text>
<line x1="90" y1="160" x2="95" y2="160" stroke="#64748b"/>
<text x="80" y="164" text-anchor="end" font-size="12" fill="#94a3b8">3</text>
<line x1="90" y1="105" x2="95" y2="105" stroke="#64748b"/>
<text x="80" y="109" text-anchor="end" font-size="12" fill="#94a3b8">4</text>
<text x="328" y="292" text-anchor="middle" font-size="12.5" fill="#e2e8f0">grado n de los polinomios</text>
<text x="34" y="160" text-anchor="middle" font-size="12.5" fill="#e2e8f0" transform="rotate(-90 34 160)">rango k</text>
<rect x="126" y="84" width="48" height="152" rx="8" fill="rgba(45,212,191,0.08)" stroke="rgba(45,212,191,0.45)" stroke-dasharray="4 3"/>
<circle cx="150" cy="215" r="6" fill="#2dd4bf"/>
<text x="184" y="219" font-size="11.5" fill="#5eead4" font-family="ui-monospace,'JetBrains Mono',monospace">ML-KEM-512</text>
<circle cx="150" cy="160" r="6" fill="#2dd4bf"/>
<text x="184" y="164" font-size="11.5" fill="#5eead4" font-family="ui-monospace,'JetBrains Mono',monospace">ML-KEM-768</text>
<circle cx="150" cy="105" r="6" fill="#2dd4bf"/>
<text x="184" y="109" font-size="11.5" fill="#5eead4" font-family="ui-monospace,'JetBrains Mono',monospace">ML-KEM-1024</text>
<text x="150" y="60" text-anchor="middle" font-size="11.5" fill="#5eead4">los estándares fijan n = 256</text>
<text x="150" y="75" text-anchor="middle" font-size="11.5" fill="#5eead4">y solo suben</text>
<line x1="300" y1="215" x2="525" y2="215" stroke="#f59e0b" stroke-width="2.5"/><path d="M525 215 l-11 -6 v12 z" fill="#f59e0b"/>
<text x="412" y="198" text-anchor="middle" font-size="11.5" fill="#fbbf24">ataque nuevo: el coste crece despacio hacia aquí</text>
<text x="412" y="236" text-anchor="middle" font-size="11" fill="#94a3b8">(casi polinómico en n)</text>
<line x1="330" y1="170" x2="330" y2="78" stroke="#f59e0b" stroke-width="2.5"/><path d="M330 78 l-6 11 h12 z" fill="#f59e0b"/>
<text x="344" y="104" font-size="11.5" fill="#fbbf24">y se dispara</text>
<text x="344" y="120" font-size="11.5" fill="#fbbf24">hacia aquí</text>
<text x="344" y="138" font-size="11" fill="#94a3b8">(k⁸ en el exponente)</text>
</svg>
<figcaption>El ataque es rápido a lo largo del dial que los estándares no tocan. Un ML-KEM más fuerte es un rango mayor, y a lo largo del rango el coste sigue siendo exponencial.</figcaption>
</figure>

El algoritmo nuevo solo es barato en una dirección. Si un sistema se reforzara aumentando $n$, lo atravesaría. Pero el coste se dispara con el rango: el enunciado comprobado por máquina lleva $k^8$ en el exponente. Y los estándares se refuerzan precisamente subiendo $k$ y dejando $n$ en 256. Como [escribe Cloudflare](https://blog.cloudflare.com/pq-is-still-safe/), por ese camino el algoritmo ni siquiera es casi polinómico, sino exponencial.

Las cifras cuestan de imaginar. El propio artículo dice que para ML-KEM-512, el conjunto de parámetros más pequeño, una de sus subrutinas tendría que trabajar con retículos de dimensión superior a $2^{10400}$. El universo observable contiene unos $2^{266}$ átomos. Los revisores del CIRG estiman que ni siquiera $2^{1000}$ operaciones cuánticas se acercarían a su coste. Los ataques que ya se conocían, también muy fuera de alcance, son muchísimo más baratos. De ahí la palabra del título: un [algoritmo galáctico](https://en.wikipedia.org/wiki/Galactic_algorithm) es el que gana sobre el papel solo a tamaños que ningún ordenador verá nunca.

Tres datos más para ponerlo en proporción:

- **Nada cambió en lo clásico.** Los revisores no encuentran ninguna mejora en los ataques con ordenadores corrientes a ningún sistema de retículos de uso general.
- **Los retículos sin estructura salen reforzados.** El ataque necesita la estructura de polinomios. Para los retículos sin ella, los otros tres artículos afianzan los fundamentos teóricos, y los revisores lo consideran evidencia relevante a favor de su seguridad.
- **Los autores de los estándares coinciden.** IBM Research, cuyos criptógrafos codiseñaron los dos estándares de retículos, [lo describe](https://research.ibm.com/blog/anthropic-pqc-security) como un avance importante en criptoanálisis teórico que hoy no supone una amenaza práctica para ninguno de los dos.

Además, es el segundo resultado de este tipo en cinco meses. En julio Anthropic [contó](https://www.anthropic.com/research/discovering-cryptographic-weaknesses) que otro de sus modelos había encontrado una simetría que nadie había aprovechado en HAWK, un esquema de firma de retículos candidato a estándar, y que con ella el coste esperado de atacar su versión más pequeña bajaba de $2^{64}$ a $2^{38}$, en unas sesenta horas de trabajo.

## Un chiste que resultó ser un mapa

**Cuatro días antes de que salieran los artículos circuló por X una tabla que explica el ambiente mejor que cualquier comunicado.** El 26 de noviembre un usuario llamado Binkg [publicó](https://x.com/dummerspast39/status/2126004567640789114) una «AI math discoveries by how fucked we are tier list», algo así como los descubrimientos matemáticos de la IA ordenados por lo jodidos que estaríamos, con el texto «These are the proofs the labs aren't publishing» (estas son las demostraciones que los laboratorios no publican). Era una broma sobre los rumores de esa semana. Se ha visto más de un millón de veces, y es un mapa bastante bueno.

<figure class="pq-fig">
<svg viewBox="0 0 600 314" role="img" aria-label="Redibujo de una lista por niveles que circuló en X el 26 de noviembre de 2026 y que ordena problemas matemáticos según lo grave que sería que una IA los resolviera. De arriba abajo: «We're fucked» contiene la factorización, las curvas elípticas, P igual a NP, SHA-256 y AES. «Quantum fix is broken» contiene los retículos, la criptografía basada en códigos, SHA-3 y ChaCha20. «Locks nobody uses» contiene emparejamientos, isogenias y HAWK. «Rewrite the textbooks» contiene la hipótesis del tiempo exponencial, la multiplicación de matrices, el noveno problema de Smale y los juegos únicos. «One guy gets a million dollars» contiene Riemann, Navier–Stokes, Yang–Mills, Hodge y Birch y Swinnerton-Dyer. «Numberphile uploads a video» contiene VP frente a VNP, Collatz, Goldbach y los primos gemelos. Marcados como resueltos este otoño con una prueba comprobada por máquina: la hipótesis del tiempo exponencial, Riemann y Navier–Stokes. Marcados como atacados sin romperse: HAWK y los retículos.">
<rect x="16" y="12" width="112" height="42" rx="5" fill="#f87171"/>
<text x="72" y="31" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">WE'RE</text>
<text x="72" y="44" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">FUCKED</text>
<rect x="134" y="12" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="177" y="37.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Factoring</text>
<rect x="224" y="12" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="267" y="30.5" text-anchor="middle" font-size="9" fill="#e2e8f0">Elliptic curves</text>
<text x="267" y="43.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#94a3b8">Bitcoin, TLS</text>
<rect x="314" y="12" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="357" y="37.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">P = NP</text>
<rect x="404" y="12" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="447" y="37.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">SHA-256</text>
<rect x="494" y="12" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="537" y="37.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">AES</text>
<rect x="16" y="58" width="112" height="42" rx="5" fill="#fdba74"/>
<text x="72" y="77" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">Quantum fix</text>
<text x="72" y="90" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">is broken</text>
<rect x="134" y="58" width="86" height="42" rx="5" fill="#23232f" stroke="#f59e0b" stroke-width="2"/>
<text x="177" y="76.5" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Lattices</text>
<text x="177" y="89.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#fbbf24">atacado</text>
<rect x="224" y="58" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="267" y="83.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Code-based</text>
<rect x="314" y="58" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="357" y="83.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">SHA-3</text>
<rect x="404" y="58" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="447" y="83.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">ChaCha20</text>
<rect x="494" y="58" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<rect x="16" y="104" width="112" height="42" rx="5" fill="#fde047"/>
<text x="72" y="123" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">Locks</text>
<text x="72" y="136" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">nobody uses</text>
<rect x="134" y="104" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="177" y="129.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Pairings (zk)</text>
<rect x="224" y="104" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="267" y="129.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Isogenies</text>
<rect x="314" y="104" width="86" height="42" rx="5" fill="#23232f" stroke="#f59e0b" stroke-width="2"/>
<text x="357" y="122.5" text-anchor="middle" font-size="10.5" fill="#e2e8f0">HAWK</text>
<text x="357" y="135.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#fbbf24">atacado</text>
<rect x="404" y="104" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<rect x="494" y="104" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<rect x="16" y="150" width="112" height="42" rx="5" fill="#86efac"/>
<text x="72" y="169" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">Rewrite the</text>
<text x="72" y="182" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">textbooks</text>
<rect x="134" y="150" width="86" height="42" rx="5" fill="#23232f" stroke="#2dd4bf" stroke-width="2"/>
<text x="177" y="162.0" text-anchor="middle" font-size="9" fill="#e2e8f0">Exponential Time</text>
<text x="177" y="175.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Hypothesis</text>
<text x="177" y="188.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="#5eead4">✓ este otoño</text>
<rect x="224" y="150" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="267" y="168.5" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Matrix</text>
<text x="267" y="181.5" text-anchor="middle" font-size="9" fill="#e2e8f0">multiplication</text>
<rect x="314" y="150" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="357" y="175.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Smale's 9th</text>
<rect x="404" y="150" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="447" y="175.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Unique Games</text>
<rect x="494" y="150" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<rect x="16" y="196" width="112" height="42" rx="5" fill="#93c5fd"/>
<text x="72" y="215" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">One guy</text>
<text x="72" y="228" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">gets $1M</text>
<rect x="134" y="196" width="86" height="42" rx="5" fill="#23232f" stroke="#2dd4bf" stroke-width="2"/>
<text x="177" y="214.5" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Riemann</text>
<text x="177" y="227.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#5eead4">✓ este otoño</text>
<rect x="224" y="196" width="86" height="42" rx="5" fill="#23232f" stroke="#2dd4bf" stroke-width="2"/>
<text x="267" y="214.5" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Navier–Stokes</text>
<text x="267" y="227.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#5eead4">✓ este otoño</text>
<rect x="314" y="196" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="357" y="221.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Yang–Mills</text>
<rect x="404" y="196" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="447" y="221.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Hodge</text>
<rect x="494" y="196" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="537" y="214.5" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Birch &</text>
<text x="537" y="227.5" text-anchor="middle" font-size="9" fill="#e2e8f0">Swinnerton-Dyer</text>
<rect x="16" y="242" width="112" height="42" rx="5" fill="#c4b5fd"/>
<text x="72" y="261" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">Numberphile</text>
<text x="72" y="274" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1a1a24">uploads a video</text>
<rect x="134" y="242" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="177" y="267.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">VP ≠ VNP</text>
<rect x="224" y="242" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="267" y="267.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Collatz</text>
<rect x="314" y="242" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="357" y="267.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Goldbach</text>
<rect x="404" y="242" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<text x="447" y="267.0" text-anchor="middle" font-size="10.5" fill="#e2e8f0">Twin primes</text>
<rect x="494" y="242" width="86" height="42" rx="5" fill="#23232f" stroke="rgba(255,255,255,0.1)"/>
<rect x="134" y="292" width="14" height="12" rx="3" fill="#23232f" stroke="#2dd4bf" stroke-width="2"/><text x="154" y="302" font-size="11" fill="#94a3b8">resuelto, prueba comprobada por máquina</text>
<rect x="360" y="292" width="14" height="12" rx="3" fill="#23232f" stroke="#f59e0b" stroke-width="2"/><text x="380" y="302" font-size="11" fill="#94a3b8">atacado, no roto</text>
</svg>
<figcaption>La lista por niveles que publicó <a href="https://x.com/dummerspast39/status/2126004567640789114">Binkg en X</a> el 26 de noviembre, redibujada, con mis marcas de lo ocurrido desde septiembre. Los resultados han ido subiendo por la tabla.</figcaption>
</figure>

Léela desde abajo. El nivel más bajo son los acertijos famosos cuya solución no cambiaría nada fuera de las matemáticas («Numberphile sube un vídeo», por el canal de YouTube). Encima, los problemas del Milenio, los del millón de dólares. Después los resultados que obligan a reescribir los libros de texto, luego las cerraduras que nadie usa, luego el nivel que la tabla llama «el arreglo cuántico está roto», y arriba del todo las cerraduras sobre las que funciona todo.

Ahora marca lo que ha pasado desde septiembre. Escribí sobre [Navier–Stokes](/es/blog/navier-stokes-blows-up) y sobre [la hipótesis de Riemann](/es/blog/riemann-hypothesis-proof), los dos en la fila del millón de dólares, y sobre la hipótesis del tiempo exponencial, en la fila de los libros de texto. HAWK, abollado en julio, está en «cerraduras que nadie usa». Y los retículos están en «el arreglo cuántico está roto», la fila a la que llegaron los artículos del 30 de noviembre, con un ataque que es real y está a una distancia galáctica de romper nada.

Destacan dos cosas. Los resultados han ido subiendo, fila a fila. Y la fila de arriba incluye la factorización y las curvas elípticas, las dos cerraduras de clave pública de uso diario, que para caer no necesitan ninguna matemática nueva: el algoritmo existe desde 1994 y solo falta la máquina.

## Entonces, ¿por qué correr si no hay nada roto?

**Esta es la parte que parece una contradicción: aparece un ataque a las cerraduras nuevas, y la respuesta es instalar las cerraduras nuevas más deprisa.** Veo cuatro razones, y encajan entre sí.

**Las que están en peligro son las cerraduras viejas.** Un ataque galáctico a los retículos no cambia nada para RSA ni para las curvas elípticas, que caen ante el algoritmo de Shor con una fracción mínima de ese coste. Los revisores lo dicen sin rodeos: retrasar la transición alargaría la dependencia de sistemas que se pueden romper con muchos menos recursos cuánticos.

**El tráfico grabado no espera.** Lo que se coseche este año solo está protegido por las cerraduras viejas.

**La evidencia detrás de todas las cerraduras acaba de debilitarse.** Esta me parece la más importante, y es lo que de verdad dice el comunicado del gobierno. «Se ha intentado durante décadas y no se ha podido» es una evidencia fuerte cuando quienes lo intentan son unos cientos de especialistas. Lo es menos cuando ha llegado un tipo nuevo de matemático que lo lee todo, no se cansa y acaba de producir un resultado de 283 páginas en un campo donde un experto humano publica un puñado de artículos al año. Los revisores esperan que el ataque se mejore pronto y dicen que la pregunta abierta es si las mejoras llegarán a alcanzar los estándares. [Scott Aaronson](https://scottaaronson.blog/?p=10405), que investiga en computación cuántica, escribió que le incomoda profundamente cualquier criptosistema cuya seguridad descanse solo en factores constantes.

**Cambiar las cerraduras lleva una década.** Cloudflare empezó en 2019 y dice que el 73 % del tráfico humano que transporta ya va con cifrado post-cuántico. La mayoría de las organizaciones no ha empezado ni a listar dónde tiene las claves.

Por eso el consejo de los criptógrafos va más allá de «migrad». Piden elegir el nivel de seguridad más alto que uno pueda permitirse, combinar una cerradura vieja y una nueva de modo que tengan que fallar las dos (un *híbrido*), construir sistemas en los que un esquema se pueda cambiar rápido, y piden al NIST que estandarice más esquemas basados en matemáticas distintas, aunque cueste algo de eficiencia.

Tengo que ser claro sobre lo que el registro público no explica. El consejero delegado de Cloudflare escribió que a su empresa la habían informado «de algo» y recomendó dar por afectado todo lo que usara RSA o curvas elípticas. Nada de lo publicado respalda eso para las curvas elípticas. Jonas Nick, coautor del estándar de firmas de Bitcoin, [dijo](https://www.coindesk.com/business/2026/12/03/bitcoin-slid-on-a-cryptography-warning-that-never-said-which-systems-were-at-risk) que la evidencia era muy escasa, y el desarrollador Jameson Lopp resumió los avisos así: no están diciendo nada concreto. Yo solo sé lo que es público, y lo público son las matemáticas de arriba.

## Bitcoin: otra cerradura, el mismo plazo

**Bitcoin cayó [cerca de un 10 % en un día](https://finance.yahoo.com/markets/crypto/articles/bitcoin-plunges-10-nsa-big-103011116.html), hasta unos 53.500 dólares, con un mínimo cerca de 50.800, su nivel más bajo desde agosto de 2024.** Ether perdió alrededor de un 8 %.

Los artículos sobre retículos no tienen nada que ver con él. Bitcoin no usa retículos: firma las transacciones con curvas elípticas (una curva llamada [secp256k1](https://en.bitcoin.it/wiki/Secp256k1)) y protege las direcciones con la función hash SHA-256. El criptógrafo Nadim Kobeissi señaló que el resultado no concierne a RSA y que no afecta a Bitcoin ni a Ethereum tal como están desplegados hoy.

Pero la caída apuntaba a algo cierto. La cerradura de Bitcoin es de las viejas, de las que abre el algoritmo de Shor, y Bitcoin lo tiene peor que un banco para cambiarla, por dos razones.

**Sus claves son públicas y se quedan públicas.** Una dirección de Bitcoin es una huella (un hash) de una clave pública, y la clave en sí solo aparece en el registro cuando se gastan las monedas. Quien reutiliza una dirección, o guarda monedas en los formatos más antiguos, que publicaban la clave tal cual, la tiene expuesta para siempre. Glassnode, una firma de análisis, [las contó en mayo](https://research.glassnode.com/measuring-bitcoins-quantum-exposed-supply/): 6,04 millones de BTC, el 30,2 % de todas las monedas emitidas. En octubre era el 31,2 %.

<figure class="pq-fig">
<svg viewBox="0 0 600 162" role="img" aria-label="Oferta de Bitcoin según la exposición de sus claves públicas, Glassnode, mayo de 2026. El 9,6 por ciento, 1,92 millones de BTC, está expuesto por diseño: las salidas más antiguas, multifirma desnuda y Taproot. El 20,6 por ciento, 4,12 millones de BTC, está expuesto por uso: direcciones reutilizadas y gastos parciales. El 69,8 por ciento no tiene la clave expuesta mientras no se mueve.">
<rect x="40" y="62" width="49.9" height="38" fill="#f59e0b"/>
<rect x="89.9" y="62" width="107.1" height="38" fill="#fbbf24" opacity="0.6"/>
<rect x="197.0" y="62" width="363.0" height="38" fill="#2dd4bf" opacity="0.35"/>
<path d="M40 52 v-8 h157.0 v8" fill="none" stroke="#fbbf24" stroke-width="1.2"/>
<text x="40" y="32" font-size="12.5" font-weight="700" fill="#fbbf24">6,04 M BTC con la clave pública visible en el registro (30,2 %)</text>
<line x1="65.0" y1="100" x2="65.0" y2="118" stroke="#64748b"/>
<text x="40" y="132" font-size="11.5" fill="#fbbf24">expuesto por diseño</text>
<text x="40" y="148" font-size="11" fill="#94a3b8">1,92 M BTC · 9,6 %</text>
<line x1="143.5" y1="100" x2="143.5" y2="118" stroke="#64748b"/>
<text x="151.5" y="132" font-size="11.5" fill="#fbbf24">expuesto por uso</text>
<text x="151.5" y="148" font-size="11" fill="#94a3b8">4,12 M BTC · 20,6 %</text>
<text x="378.5" y="79" text-anchor="middle" font-size="12" fill="#e2e8f0">clave oculta mientras no se mueve</text>
<text x="378.5" y="94" text-anchor="middle" font-size="11" fill="#e2e8f0">13,96 M BTC · 69,8 %</text>
</svg>
<figcaption>«Expuesto por diseño» son las monedas más antiguas, que publicaban la clave tal cual, y Taproot. «Expuesto por uso» es la reutilización de direcciones: un gasto anterior ya reveló la clave. Fuente: Glassnode, mayo de 2026.</figcaption>
</figure>

**Nadie puede cambiar la cerradura por ti.** Un banco rota sus claves en un fin de semana. En una cadena de bloques cada dueño tiene que mover sus propias monedas con su propia clave, y las monedas de quien ha muerto, o perdió la clave, o es Satoshi Nakamoto, no se pueden mover.

## Qué tendrían que cambiar las criptomonedas

**Tres cosas, y la difícil no es técnica.**

**Primero, dejar de exponer claves.** [BIP-360](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki), una propuesta en borrador, añade un tipo de dirección nuevo que elimina la vía por la que el formato más reciente (Taproot) revela su clave. Es una actualización compatible, un *soft fork*. Sus autores son claros con su límite: protege las monedas en reposo, y no protege una transacción durante los minutos que pasan entre que se emite y se confirma, cuando la clave ya está a la vista y las monedas aún no se han movido.

**Segundo, firmas nuevas, y son grandes.** Una firma de Bitcoin ocupa hoy 64 bytes. Las post-cuánticas, no.

<figure class="pq-fig">
<svg viewBox="0 0 600 170" role="img" aria-label="Tamaño de las firmas en bytes. Una firma Schnorr de Bitcoin ocupa 64 bytes. ML-DSA-44, la firma de retículos más pequeña del estándar del NIST, ocupa 2.420 bytes, unas 38 veces más. SLH-DSA-SHA2-128s, la más pequeña basada en funciones hash, ocupa 7.856 bytes, unas 123 veces más.">
<text x="20" y="41" font-size="12.5" fill="#e2e8f0">Schnorr (Bitcoin hoy)</text>
<rect x="200" y="24" width="4.0" height="24" rx="3" fill="#2dd4bf" opacity="1"/>
<text x="214.0" y="41" font-size="12" fill="#94a3b8">64 bytes</text>
<text x="20" y="91" font-size="12.5" fill="#e2e8f0">ML-DSA-44 (retículos)</text>
<rect x="200" y="74" width="101.7" height="24" rx="3" fill="#f59e0b" opacity="1"/>
<text x="311.7" y="91" font-size="12" fill="#94a3b8">2.420 bytes · 38×</text>
<text x="20" y="141" font-size="12.5" fill="#e2e8f0">SLH-DSA-128s (hashes)</text>
<rect x="200" y="124" width="330.0" height="24" rx="3" fill="#fbbf24" opacity="0.75"/>
<text x="520.0" y="141" text-anchor="end" font-size="12" font-weight="700" fill="#1a1a24">7.856 bytes · 123×</text>
</svg>
<figcaption>Tamaños de NIST FIPS 204 y FIPS 205. La firma de retículos es la opción post-cuántica compacta; la que solo depende de funciones hash es el triple de grande.</figcaption>
</figure>

Cada firma la guardan todos los nodos para siempre, y el espacio de bloque es por lo que pujan los usuarios. Firmas cuarenta veces más grandes suponen menos transacciones por bloque o bloques mayores, una pelea que Bitcoin ya ha tenido. Hay además una ironía: la opción compacta es la familia de los retículos, la que acaba de recibir un golpe en su reputación a largo plazo, y la familia que solo depende de funciones hash es la voluminosa. El camino de Ethereum es que cada cuenta elija su propio esquema de firma (sus investigadores mantienen [una lista de tareas](https://ethresear.ch/t/tasklist-for-post-quantum-eth/21296) con todo lo demás que hay que cambiar), y Vitalik Buterin esbozó en 2024 [un plan de emergencia](https://ethresear.ch/t/how-to-hard-fork-to-save-most-users-funds-in-a-quantum-emergency/18901): volver al estado anterior al robo, congelar las cuentas corrientes y dejar que los dueños recuperen los fondos demostrando que conocen la semilla de la que sale la clave.

**Tercero, un plazo para las monedas que nunca se mueven.** [BIP-361](https://github.com/bitcoin/bips/blob/master/bip-0361.mediawiki), también en borrador, propone uno: unos tres años después de la activación la red dejaría de aceptar pagos a los tipos de dirección vulnerables, y dos años más tarde dejaría de aceptar las firmas antiguas. Las monedas no migradas para entonces quedarían sin poder gastarse salvo que su dueño demuestre la propiedad de otra forma, y para el formato más antiguo no se conoce ninguna. La alternativa es dejar esas monedas, alrededor de un millón de ellas atribuidas a Satoshi, a quien construya antes la máquina. Congelar el dinero de otros o dejárselo a un ladrón: esa es una pregunta sobre qué es Bitcoin, y no la responde ningún algoritmo. Adam Back, uno de sus primeros colaboradores, defendió en abril las actualizaciones opcionales frente a una congelación forzosa.

Ninguna de estas propuestas tiene fecha de activación.

## Con qué quedarse

- **Esta semana no se ha roto nada.** El nuevo ataque a los retículos es matemática de verdad y, a los tamaños en uso, está galácticamente fuera de alcance. Lo dicen los propios comunicados.
- **El aviso va de las cerraduras viejas y del tiempo.** RSA y las curvas elípticas son las que un ordenador cuántico abre barato, el tráfico se está grabando ahora, y sustituir la criptografía lleva años.
- **Lo que ha cambiado es quién hace las matemáticas.** Cada cerradura es una conjetura sostenida por intentos fallidos, y hay una fuente nueva e incansable de intentos. Yo esperaría más resultados como este, y la respuesta sensata es la de los criptógrafos: híbridos, el nivel de seguridad más alto y sistemas hechos para poder cambiar de esquema.
- **El problema de Bitcoin es de gobernanza.** Las matemáticas del arreglo existen. La decisión sobre tres de cada diez monedas con la clave expuesta, y sobre las que nadie moverá nunca, no.
- **Si llevas sistemas,** la pregunta útil es cuánto tardarías en encontrar y sustituir todas las claves RSA y de curva elíptica de las que dependes. En la mayoría de las organizaciones nadie sabe la respuesta.

Y para quien lea esto en el móvil y se pregunte si tiene que hacer algo esta noche: no. Tu navegador probablemente lleva un par de años usando un intercambio de claves post-cuántico sin avisarte.

---

*Fuentes: el [comunicado conjunto de ONCD, NSA y CISA](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities) y el de las empresas tal como lo publicaron [Anthropic](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) y [OpenAI](https://openai.com/index/joint-statement-post-quantum-cryptography/); los [cuatro artículos de Anthropic sobre retículos y su formalización en Lean](https://github.com/anthropics/formal-math/tree/main/lattices); la [valoración del CIRG](https://cirg.org/statements/1/); [IBM Research](https://research.ibm.com/blog/anthropic-pqc-security), [Cloudflare](https://blog.cloudflare.com/pq-is-still-safe/) y [Scott Aaronson](https://scottaaronson.blog/?p=10405) sobre el resultado; [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final), [204](https://csrc.nist.gov/pubs/fips/204/final) y [205](https://csrc.nist.gov/pubs/fips/205/final) del NIST; la [medición de oferta expuesta](https://research.glassnode.com/measuring-bitcoins-quantum-exposed-supply/) de Glassnode; [BIP-360](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki) y [BIP-361](https://github.com/bitcoin/bips/blob/master/bip-0361.mediawiki). Los precios son los que publicaron Unchained y CoinDesk el 3 de diciembre de 2026.*
