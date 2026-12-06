---
title: "Cambiad las cerraduras: las matemáticas detrás del aviso post-cuántico y lo que le toca hacer a Bitcoin"
description: "El 2 de diciembre el gobierno de EE. UU. y ocho tecnológicas pidieron pasar a la criptografía post-cuántica cuanto antes, y Bitcoin cayó cerca de un 10 %. He leído los comunicados y los artículos que hay detrás. La preocupación viene de las matemáticas: cada cerradura de internet es un problema que nadie ha demostrado que sea difícil, y este otoño una máquina encontró una entrada nueva a la más reciente."
pubDate: 2026-12-04
tags: ["IA", "Matemáticas", "Criptografía", "Computación cuántica", "Bitcoin", "Anthropic"]
lang: es
translationKey: post-quantum-warning-mathematics
heroImage: "/blog/post-quantum-warning-mathematics.png"
linkedinImage: "/blog/post-quantum-warning-mathematics-linkedin.png"
---

> **Actualización, 6 de diciembre de 2026.** El 5 de diciembre OpenAI y Anthropic publicaron un [comunicado conjunto](https://www.anthropic.com/news/joint-statement-cryptography): al probar modelos que aún no han lanzado, sus investigadores encontraron, cada uno por su lado, «debilidades en parte de la criptografía que protege internet». No dicen en qué sistemas ni publicarán cómo las encontraron. Según el comunicado, están en las matemáticas de fondo y siempre han estado ahí, no tienen relación con los papers de retículos de Anthropic que cuento más abajo, no afectan a los estándares poscuánticos del NIST y no son una amenaza inmediata. Las dos empresas cambiarán sus propios sistemas a los candados nuevos en el primer semestre de 2027. No cambia el argumento del artículo, lo refuerza: lo urgente son los candados viejos y quién hace ahora las matemáticas. En la práctica, no se ha roto nada.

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
<line x1="70" y1="60" x2="535" y2="60" stroke="#64748b" stroke-width="2"/>
<circle cx="70" cy="60" r="7" fill="#2dd4bf"/>
<text x="70" y="36" text-anchor="middle" font-size="15" font-weight="700" fill="#5eead4">16 nov</text>
<text x="70" y="92" text-anchor="middle" font-size="12" fill="#e2e8f0">Resultados enseñados</text>
<text x="70" y="110" text-anchor="middle" font-size="12" fill="#94a3b8">a criptógrafos</text>
<circle cx="205" cy="60" r="7" fill="#2dd4bf"/>
<text x="205" y="36" text-anchor="middle" font-size="15" font-weight="700" fill="#5eead4">30 nov</text>
<text x="205" y="92" text-anchor="middle" font-size="12" fill="#e2e8f0">Cuatro artículos</text>
<text x="205" y="110" text-anchor="middle" font-size="12" fill="#94a3b8">revisores: «galáctico»</text>
<circle cx="375" cy="60" r="7" fill="#f59e0b"/>
<text x="375" y="36" text-anchor="middle" font-size="15" font-weight="700" fill="#fbbf24">2 dic</text>
<text x="375" y="92" text-anchor="middle" font-size="12" fill="#e2e8f0">Gobierno y 8 empresas</text>
<text x="375" y="110" text-anchor="middle" font-size="12" fill="#94a3b8">piden migrar ya</text>
<circle cx="535" cy="60" r="7" fill="#f59e0b"/>
<text x="535" y="36" text-anchor="middle" font-size="15" font-weight="700" fill="#fbbf24">3 dic</text>
<text x="535" y="92" text-anchor="middle" font-size="12" fill="#e2e8f0">Bitcoin cae</text>
<text x="535" y="110" text-anchor="middle" font-size="12" fill="#94a3b8">cerca de un 10 %</text>
</svg>
<figcaption>Las matemáticas llevaban dos días publicadas cuando salieron los comunicados. El mercado reaccionó a los comunicados.</figcaption>
</figure>

El 16 de noviembre Anthropic enseñó en privado a un grupo de criptógrafos unos resultados sobre *retículos* (*lattices*), las matemáticas que hay debajo de los nuevos estándares de cifrado. El 30 de noviembre [los publicó](https://github.com/anthropics/formal-math/tree/main/lattices): cuatro artículos, con las demostraciones comprobadas por ordenador en [Lean](https://lean-lang.org/), un lenguaje para escribir demostraciones que una máquina puede verificar. El repositorio dice que los resultados «were discovered by an internal research Claude model», es decir, que los descubrió un modelo interno de investigación. Ese mismo día los criptógrafos, que firman como Cryptography Incident Review Group (CIRG), publicaron [su valoración](https://cirg.org/statements/1/).

Dos días después llegó el comunicado del gobierno, firmado por la Oficina del Director Nacional de Ciberseguridad, la Agencia de Seguridad Nacional (NSA) y la agencia de ciberseguridad CISA. Es corto y no nombra ninguna empresa ni ningún artículo. Dice que los modelos de IA más avanzados han demostrado la capacidad de resolver algunos de los problemas más complejos y hasta ahora sin resolver de las matemáticas, que las empresas de IA han comunicado descubrimientos que afectan a la seguridad de parte de la criptografía en uso, y que esos avances no suponen una amenaza inmediata y generalizada para ella. Y a continuación pide a la industria y a la administración que se actualicen sin demora.

El comunicado de las empresas son dos frases. Esto es todo, tal como lo publicó OpenAI:

![Publicación de OpenAI en X con el comunicado conjunto de Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI y Oracle sobre la transición a la criptografía post-cuántica, 3 de diciembre de 2026](/blog/post-quantum-warning-mathematics-openai-post.jpg)

Fíjate en el motivo que da. La palabra «cuántico» aparece una sola vez, en el nombre de la transición que el gobierno ya tenía en marcha. La razón que se da para la prisa es que las máquinas ya hacen matemáticas.

## Cada cerradura es un problema de matemáticas que nadie ha resuelto

**El cifrado que protege una transferencia bancaria o un mensaje de chat descansa en un problema que es fácil en un sentido y, hasta donde se sabe, imposible en el otro.**

El ejemplo clásico es la multiplicación. Dame dos números primos de 300 cifras cada uno y los multiplico en un instante. Dame el producto, de 600 cifras, y pídeme los dos primos: el mejor método conocido tardaría más que la edad del universo. Esa diferencia es [RSA](https://es.wikipedia.org/wiki/RSA), de 1977: el producto es la clave pública y los primos son la privada.

El otro pilar son las [curvas elípticas](https://es.wikipedia.org/wiki/Criptograf%C3%ADa_de_curva_el%C3%ADptica). Ahí el sentido fácil es «sal de un punto de una curva y da un número secreto de pasos», y el difícil es «aquí tienes la salida y la llegada: ¿cuántos pasos han sido?». Hace el mismo trabajo que RSA con claves mucho más pequeñas, y por eso protege la mayoría de las conexiones web y todas las transacciones de Bitcoin.

<figure class="pq-fig">
<svg viewBox="0 0 600 274" role="img" aria-label="Dos calles de sentido único. A la izquierda, RSA: multiplicar los primos 61 y 53 da 3233 en un paso, mientras que recuperar los dos primos a partir de 3233 obliga a buscar; con primos de 300 cifras la búsqueda duraría más que el universo. A la derecha, una curva elíptica: salir de un punto G y dar un número secreto de saltos por la curva es rápido, mientras que averiguar el número de saltos a partir de la salida y la llegada es la dirección difícil.">
<text x="145" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="#e2e8f0">RSA: multiplicar</text>
<rect x="40" y="52" width="60" height="38" rx="6" fill="#23232f" stroke="#2dd4bf"/><text x="70" y="77" text-anchor="middle" font-size="16" font-weight="700" fill="#5eead4">61</text>
<rect x="125" y="52" width="60" height="38" rx="6" fill="#23232f" stroke="#2dd4bf"/><text x="155" y="77" text-anchor="middle" font-size="16" font-weight="700" fill="#5eead4">53</text>
<text x="112" y="77" text-anchor="middle" font-size="16" fill="#94a3b8">×</text>
<rect x="85" y="150" width="120" height="40" rx="6" fill="#23232f" stroke="#f59e0b"/><text x="145" y="176" text-anchor="middle" font-size="17" font-weight="700" fill="#fbbf24">3233</text>
<line x1="105" y1="96" x2="105" y2="140" stroke="#2dd4bf" stroke-width="2.5"/><path d="M105 146 l-6 -11 h12 z" fill="#2dd4bf"/>
<line x1="185" y1="144" x2="185" y2="102" stroke="#f59e0b" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M185 96 l-6 11 h12 z" fill="#f59e0b"/>
<text x="97" y="122" text-anchor="end" font-size="10.5" fill="#5eead4">fácil</text>
<text x="195" y="122" font-size="10.5" fill="#fbbf24">difícil</text>
<text x="145" y="212" text-anchor="middle" font-size="11" fill="#5eead4">fácil: una multiplicación</text>
<text x="145" y="228" text-anchor="middle" font-size="11" fill="#fbbf24">difícil: ¿qué dos primos?</text>
<text x="145" y="250" text-anchor="middle" font-size="10.5" fill="#94a3b8">con primos de 300 cifras,</text>
<text x="145" y="264" text-anchor="middle" font-size="10.5" fill="#94a3b8">más que la edad del universo</text>
<line x1="300" y1="40" x2="300" y2="262" stroke="rgba(255,255,255,0.1)"/>
<text x="455" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="#e2e8f0">Curva elíptica: saltar</text>
<path d="M573.0 209.4 L571.9 208.6 L570.8 207.7 L569.6 206.9 L568.5 206.1 L567.4 205.3 L566.3 204.5 L565.1 203.6 L564.0 202.8 L562.9 202.0 L561.8 201.2 L560.6 200.4 L559.5 199.7 L558.4 198.9 L557.3 198.1 L556.1 197.3 L555.0 196.6 L553.9 195.8 L552.8 195.0 L551.6 194.3 L550.5 193.5 L549.4 192.8 L548.3 192.0 L547.1 191.3 L546.0 190.5 L544.9 189.8 L543.8 189.1 L542.6 188.4 L541.5 187.6 L540.4 186.9 L539.3 186.2 L538.1 185.5 L537.0 184.8 L535.9 184.1 L534.8 183.4 L533.6 182.8 L532.5 182.1 L531.4 181.4 L530.3 180.8 L529.1 180.1 L528.0 179.4 L526.9 178.8 L525.8 178.1 L524.6 177.5 L523.5 176.9 L522.4 176.2 L521.3 175.6 L520.1 175.0 L519.0 174.4 L517.9 173.8 L516.8 173.2 L515.6 172.6 L514.5 172.0 L513.4 171.4 L512.3 170.9 L511.1 170.3 L510.0 169.7 L508.9 169.2 L507.8 168.6 L506.6 168.1 L505.5 167.6 L504.4 167.0 L503.3 166.5 L502.1 166.0 L501.0 165.5 L499.9 165.0 L498.8 164.5 L497.6 164.0 L496.5 163.6 L495.4 163.1 L494.3 162.6 L493.1 162.2 L492.0 161.7 L490.9 161.3 L489.8 160.9 L488.6 160.5 L487.5 160.0 L486.4 159.6 L485.3 159.2 L484.1 158.9 L483.0 158.5 L481.9 158.1 L480.8 157.8 L479.6 157.4 L478.5 157.1 L477.4 156.7 L476.3 156.4 L475.1 156.1 L474.0 155.8 L472.9 155.5 L471.8 155.2 L470.6 154.9 L469.5 154.6 L468.4 154.4 L467.3 154.1 L466.1 153.9 L465.0 153.7 L463.9 153.4 L462.8 153.2 L461.6 153.0 L460.5 152.8 L459.4 152.6 L458.3 152.4 L457.1 152.3 L456.0 152.1 L454.9 152.0 L453.8 151.8 L452.6 151.7 L451.5 151.5 L450.4 151.4 L449.3 151.3 L448.1 151.2 L447.0 151.1 L445.9 151.0 L444.8 150.9 L443.6 150.8 L442.5 150.8 L441.4 150.7 L440.3 150.6 L439.1 150.6 L438.0 150.5 L436.9 150.5 L435.8 150.4 L434.6 150.4 L433.5 150.4 L432.4 150.3 L431.3 150.3 L430.1 150.3 L429.0 150.3 L427.9 150.3 L426.8 150.3 L425.6 150.2 L424.5 150.2 L423.4 150.2 L422.3 150.2 L421.1 150.2 L420.0 150.2 L418.9 150.2 L417.8 150.2 L416.6 150.2 L415.5 150.2 L414.4 150.2 L413.3 150.2 L412.1 150.2 L411.0 150.2 L409.9 150.2 L408.8 150.2 L407.6 150.2 L406.5 150.2 L405.4 150.2 L404.3 150.1 L403.1 150.1 L402.0 150.1 L400.9 150.1 L399.8 150.0 L398.6 150.0 L397.5 150.0 L396.4 149.9 L395.3 149.8 L394.1 149.8 L393.0 149.7 L391.9 149.6 L390.8 149.6 L389.6 149.5 L388.5 149.4 L387.4 149.3 L386.3 149.2 L385.1 149.0 L384.0 148.9 L382.9 148.8 L381.8 148.6 L380.6 148.5 L379.5 148.3 L378.4 148.1 L377.3 147.9 L376.1 147.7 L375.0 147.5 L373.9 147.2 L372.8 147.0 L371.6 146.7 L370.5 146.4 L369.4 146.1 L368.3 145.8 L367.1 145.4 L366.0 145.0 L364.9 144.6 L363.8 144.2 L362.6 143.8 L361.5 143.3 L360.4 142.8 L359.3 142.2 L358.1 141.6 L357.0 141.0 L355.9 140.3 L354.8 139.5 L353.6 138.7 L352.5 137.8 L351.4 136.8 L350.3 135.6 L349.1 134.3 L348.0 132.6 L346.9 130.4 L345.8 125.0 L345.8 125.0 L346.9 119.6 L348.0 117.4 L349.1 115.7 L350.3 114.4 L351.4 113.2 L352.5 112.2 L353.6 111.3 L354.8 110.5 L355.9 109.7 L357.0 109.0 L358.1 108.4 L359.3 107.8 L360.4 107.2 L361.5 106.7 L362.6 106.2 L363.8 105.8 L364.9 105.4 L366.0 105.0 L367.1 104.6 L368.3 104.2 L369.4 103.9 L370.5 103.6 L371.6 103.3 L372.8 103.0 L373.9 102.8 L375.0 102.5 L376.1 102.3 L377.3 102.1 L378.4 101.9 L379.5 101.7 L380.6 101.5 L381.8 101.4 L382.9 101.2 L384.0 101.1 L385.1 101.0 L386.3 100.8 L387.4 100.7 L388.5 100.6 L389.6 100.5 L390.8 100.4 L391.9 100.4 L393.0 100.3 L394.1 100.2 L395.3 100.2 L396.4 100.1 L397.5 100.0 L398.6 100.0 L399.8 100.0 L400.9 99.9 L402.0 99.9 L403.1 99.9 L404.3 99.9 L405.4 99.8 L406.5 99.8 L407.6 99.8 L408.8 99.8 L409.9 99.8 L411.0 99.8 L412.1 99.8 L413.3 99.8 L414.4 99.8 L415.5 99.8 L416.6 99.8 L417.8 99.8 L418.9 99.8 L420.0 99.8 L421.1 99.8 L422.3 99.8 L423.4 99.8 L424.5 99.8 L425.6 99.8 L426.8 99.7 L427.9 99.7 L429.0 99.7 L430.1 99.7 L431.3 99.7 L432.4 99.7 L433.5 99.6 L434.6 99.6 L435.8 99.6 L436.9 99.5 L438.0 99.5 L439.1 99.4 L440.3 99.4 L441.4 99.3 L442.5 99.2 L443.6 99.2 L444.8 99.1 L445.9 99.0 L447.0 98.9 L448.1 98.8 L449.3 98.7 L450.4 98.6 L451.5 98.5 L452.6 98.3 L453.8 98.2 L454.9 98.0 L456.0 97.9 L457.1 97.7 L458.3 97.6 L459.4 97.4 L460.5 97.2 L461.6 97.0 L462.8 96.8 L463.9 96.6 L465.0 96.3 L466.1 96.1 L467.3 95.9 L468.4 95.6 L469.5 95.4 L470.6 95.1 L471.8 94.8 L472.9 94.5 L474.0 94.2 L475.1 93.9 L476.3 93.6 L477.4 93.3 L478.5 92.9 L479.6 92.6 L480.8 92.2 L481.9 91.9 L483.0 91.5 L484.1 91.1 L485.3 90.8 L486.4 90.4 L487.5 90.0 L488.6 89.5 L489.8 89.1 L490.9 88.7 L492.0 88.3 L493.1 87.8 L494.3 87.4 L495.4 86.9 L496.5 86.4 L497.6 86.0 L498.8 85.5 L499.9 85.0 L501.0 84.5 L502.1 84.0 L503.3 83.5 L504.4 83.0 L505.5 82.4 L506.6 81.9 L507.8 81.4 L508.9 80.8 L510.0 80.3 L511.1 79.7 L512.3 79.1 L513.4 78.6 L514.5 78.0 L515.6 77.4 L516.8 76.8 L517.9 76.2 L519.0 75.6 L520.1 75.0 L521.3 74.4 L522.4 73.8 L523.5 73.1 L524.6 72.5 L525.8 71.9 L526.9 71.2 L528.0 70.6 L529.1 69.9 L530.3 69.2 L531.4 68.6 L532.5 67.9 L533.6 67.2 L534.8 66.6 L535.9 65.9 L537.0 65.2 L538.1 64.5 L539.3 63.8 L540.4 63.1 L541.5 62.4 L542.6 61.6 L543.8 60.9 L544.9 60.2 L546.0 59.5 L547.1 58.7 L548.3 58.0 L549.4 57.2 L550.5 56.5 L551.6 55.7 L552.8 55.0 L553.9 54.2 L555.0 53.4 L556.1 52.7 L557.3 51.9 L558.4 51.1 L559.5 50.3 L560.6 49.6 L561.8 48.8 L562.9 48.0 L564.0 47.2 L565.1 46.4 L566.3 45.5 L567.4 44.7 L568.5 43.9 L569.6 43.1 L570.8 42.3 L571.9 41.4 L573.0 40.6" fill="none" stroke="#64748b" stroke-width="2"/>
<line x1="357.5" y1="108.8" x2="420.3" y2="99.8" stroke="#2dd4bf" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.8"/>
<line x1="420.3" y1="99.8" x2="486.6" y2="159.7" stroke="#2dd4bf" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.8"/>
<line x1="486.6" y1="159.7" x2="498.8" y2="85.5" stroke="#2dd4bf" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.8"/>
<line x1="498.8" y1="85.5" x2="411.9" y2="150.2" stroke="#2dd4bf" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.8"/>
<circle cx="357.5" cy="108.8" r="5" fill="#2dd4bf"/>
<text x="365.5" y="101.8" font-size="11.5" font-weight="700" fill="#5eead4" stroke="#1a1a24" stroke-width="3.5" paint-order="stroke">G</text>
<circle cx="420.3" cy="99.8" r="5" fill="#2dd4bf"/>
<text x="428.3" y="92.8" font-size="11.5" font-weight="700" fill="#5eead4" stroke="#1a1a24" stroke-width="3.5" paint-order="stroke"></text>
<circle cx="486.6" cy="159.7" r="5" fill="#2dd4bf"/>
<text x="494.6" y="152.7" font-size="11.5" font-weight="700" fill="#5eead4" stroke="#1a1a24" stroke-width="3.5" paint-order="stroke"></text>
<circle cx="498.8" cy="85.5" r="5" fill="#2dd4bf"/>
<text x="506.8" y="78.5" font-size="11.5" font-weight="700" fill="#5eead4" stroke="#1a1a24" stroke-width="3.5" paint-order="stroke"></text>
<circle cx="411.9" cy="150.2" r="5" fill="#f59e0b"/>
<text x="419.9" y="143.2" font-size="11.5" font-weight="700" fill="#fbbf24" stroke="#1a1a24" stroke-width="3.5" paint-order="stroke">kG</text>
<text x="455" y="234" text-anchor="middle" font-size="11" fill="#5eead4">fácil: sal de G y da k saltos</text>
<text x="455" y="250" text-anchor="middle" font-size="11" fill="#fbbf24">difícil: dados G y la llegada, halla k</text>
</svg>
<figcaption>Las dos cerraduras de uso diario. Cada una es un cálculo rápido hacia delante y, hasta donde se sabe, imposible hacia atrás. La curva dibujada tiene la forma de la de Bitcoin, y² = x³ + 7; la real vive sobre números enteros y parece una nube de puntos.</figcaption>
</figure>

Lo incómodo está en «hasta donde se sabe». **Nadie ha demostrado que factorizar sea difícil**, ni que lo sea contar pasos en una curva. Una demostración así resolvería [P frente a NP](https://es.wikipedia.org/wiki/Clases_de_complejidad_P_y_NP), la pregunta abierta más famosa de la informática, y no estamos ni cerca. Lo que tenemos es un tipo concreto de evidencia: gente muy buena ha atacado estos problemas durante décadas y no ha podido.

Esa evidencia se puede evaporar. En octubre escribí sobre [la hipótesis del tiempo exponencial](/es/blog/exponential-time-hypothesis-falls), una suposición de 27 años sobre la que se habían construido cientos de resultados y que cayó dos veces en un día ante algoritmos encontrados con IA. La criptografía vive de suposiciones de esa misma clase.

## La primera grieta: un ordenador cuántico, en 1994

**Para RSA y las curvas elípticas la mala noticia tiene treinta años.** En 1994 Peter Shor encontró [un algoritmo](https://es.wikipedia.org/wiki/Algoritmo_de_Shor) que resuelve los dos problemas con rapidez en un [ordenador cuántico](https://es.wikipedia.org/wiki/Computaci%C3%B3n_cu%C3%A1ntica).

La idea cabe en un párrafo. Toma un número $a$ y mira sus potencias, $a, a^2, a^3, \dots$, quedándote solo con el resto de dividir entre el número $N$ que quieres factorizar. Los restos acaban repitiéndose, en un ciclo. La longitud de ese ciclo delata los factores de $N$. Hallarla con un ordenador corriente es tan difícil como factorizar. Un ordenador cuántico puede poner todas las potencias en superposición a la vez y hacerlas interferir de modo que lo que sobreviva sea la longitud del ciclo, igual que un prisma separa una nota del ruido. Contar pasos en una curva elíptica esconde un ciclo del mismo tipo, así que el mismo algoritmo la rompe.

El ejemplo más pequeño enseña el mecanismo entero. Para factorizar 15, toma las potencias de 7: sus restos son 1, 7, 4, 13 y vuelven a empezar.

<figure class="pq-fig">
<svg viewBox="0 0 600 288" role="img" aria-label="Cómo encuentra un ciclo el algoritmo de Shor. Arriba: los restos de las potencias de 7 al dividir entre 15 son 1, 7, 4, 13 y se repiten, un ciclo de longitud 4. Abajo: tras la interferencia cuántica, los únicos resultados con alguna probabilidad son los que están igual de espaciados, 0, 4, 8 y 12 de 16, y ese espaciado revela la longitud del ciclo.">
<text x="300" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#e2e8f0">potencias de 7, resto al dividir entre 15</text>
<rect x="56" y="106.8" width="20" height="5.2" rx="2" fill="#2dd4bf" opacity="0.95"/>
<text x="66" y="102.8" text-anchor="middle" font-size="10" fill="#e2e8f0">1</text>
<text x="66" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">0</text>
<rect x="85" y="75.6" width="20" height="36.4" rx="2" fill="#2dd4bf" opacity="0.95"/>
<text x="95" y="71.6" text-anchor="middle" font-size="10" fill="#e2e8f0">7</text>
<text x="95" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">1</text>
<rect x="114" y="91.2" width="20" height="20.8" rx="2" fill="#2dd4bf" opacity="0.95"/>
<text x="124" y="87.2" text-anchor="middle" font-size="10" fill="#e2e8f0">4</text>
<text x="124" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">2</text>
<rect x="143" y="44.4" width="20" height="67.6" rx="2" fill="#2dd4bf" opacity="0.95"/>
<text x="153" y="40.4" text-anchor="middle" font-size="10" fill="#e2e8f0">13</text>
<text x="153" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">3</text>
<rect x="172" y="106.8" width="20" height="5.2" rx="2" fill="#5eead4" opacity="0.55"/>
<text x="182" y="102.8" text-anchor="middle" font-size="10" fill="#e2e8f0">1</text>
<text x="182" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">4</text>
<rect x="201" y="75.6" width="20" height="36.4" rx="2" fill="#5eead4" opacity="0.55"/>
<text x="211" y="71.6" text-anchor="middle" font-size="10" fill="#e2e8f0">7</text>
<text x="211" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">5</text>
<rect x="230" y="91.2" width="20" height="20.8" rx="2" fill="#5eead4" opacity="0.55"/>
<text x="240" y="87.2" text-anchor="middle" font-size="10" fill="#e2e8f0">4</text>
<text x="240" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">6</text>
<rect x="259" y="44.4" width="20" height="67.6" rx="2" fill="#5eead4" opacity="0.55"/>
<text x="269" y="40.4" text-anchor="middle" font-size="10" fill="#e2e8f0">13</text>
<text x="269" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">7</text>
<rect x="288" y="106.8" width="20" height="5.2" rx="2" fill="#2dd4bf" opacity="0.95"/>
<text x="298" y="102.8" text-anchor="middle" font-size="10" fill="#e2e8f0">1</text>
<text x="298" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">8</text>
<rect x="317" y="75.6" width="20" height="36.4" rx="2" fill="#2dd4bf" opacity="0.95"/>
<text x="327" y="71.6" text-anchor="middle" font-size="10" fill="#e2e8f0">7</text>
<text x="327" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">9</text>
<rect x="346" y="91.2" width="20" height="20.8" rx="2" fill="#2dd4bf" opacity="0.95"/>
<text x="356" y="87.2" text-anchor="middle" font-size="10" fill="#e2e8f0">4</text>
<text x="356" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">10</text>
<rect x="375" y="44.4" width="20" height="67.6" rx="2" fill="#2dd4bf" opacity="0.95"/>
<text x="385" y="40.4" text-anchor="middle" font-size="10" fill="#e2e8f0">13</text>
<text x="385" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">11</text>
<rect x="404" y="106.8" width="20" height="5.2" rx="2" fill="#5eead4" opacity="0.55"/>
<text x="414" y="102.8" text-anchor="middle" font-size="10" fill="#e2e8f0">1</text>
<text x="414" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">12</text>
<rect x="433" y="75.6" width="20" height="36.4" rx="2" fill="#5eead4" opacity="0.55"/>
<text x="443" y="71.6" text-anchor="middle" font-size="10" fill="#e2e8f0">7</text>
<text x="443" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">13</text>
<rect x="462" y="91.2" width="20" height="20.8" rx="2" fill="#5eead4" opacity="0.55"/>
<text x="472" y="87.2" text-anchor="middle" font-size="10" fill="#e2e8f0">4</text>
<text x="472" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">14</text>
<rect x="491" y="44.4" width="20" height="67.6" rx="2" fill="#5eead4" opacity="0.55"/>
<text x="501" y="40.4" text-anchor="middle" font-size="10" fill="#e2e8f0">13</text>
<text x="501" y="126" text-anchor="middle" font-size="9.5" fill="#64748b">15</text>
<path d="M56 136 v6 h105 v-6" fill="none" stroke="#fbbf24" stroke-width="1.2"/>
<text x="108.5" y="156" text-anchor="middle" font-size="11" fill="#fbbf24">ciclo de longitud 4</text>
<text x="524" y="126" font-size="9.5" fill="#64748b">exponente</text>
<text x="300" y="184" text-anchor="middle" font-size="13" font-weight="700" fill="#e2e8f0">lo que mide el ordenador cuántico tras la interferencia</text>
<line x1="50" y1="262" x2="520" y2="262" stroke="#64748b"/>
<rect x="60" y="214" width="12" height="48" rx="2" fill="#f59e0b"/>
<text x="66" y="276" text-anchor="middle" font-size="9.5" fill="#fbbf24">0</text>
<rect x="89" y="260" width="12" height="2" fill="#64748b"/>
<text x="95" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">1</text>
<rect x="118" y="260" width="12" height="2" fill="#64748b"/>
<text x="124" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">2</text>
<rect x="147" y="260" width="12" height="2" fill="#64748b"/>
<text x="153" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">3</text>
<rect x="176" y="214" width="12" height="48" rx="2" fill="#f59e0b"/>
<text x="182" y="276" text-anchor="middle" font-size="9.5" fill="#fbbf24">4</text>
<rect x="205" y="260" width="12" height="2" fill="#64748b"/>
<text x="211" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">5</text>
<rect x="234" y="260" width="12" height="2" fill="#64748b"/>
<text x="240" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">6</text>
<rect x="263" y="260" width="12" height="2" fill="#64748b"/>
<text x="269" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">7</text>
<rect x="292" y="214" width="12" height="48" rx="2" fill="#f59e0b"/>
<text x="298" y="276" text-anchor="middle" font-size="9.5" fill="#fbbf24">8</text>
<rect x="321" y="260" width="12" height="2" fill="#64748b"/>
<text x="327" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">9</text>
<rect x="350" y="260" width="12" height="2" fill="#64748b"/>
<text x="356" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">10</text>
<rect x="379" y="260" width="12" height="2" fill="#64748b"/>
<text x="385" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">11</text>
<rect x="408" y="214" width="12" height="48" rx="2" fill="#f59e0b"/>
<text x="414" y="276" text-anchor="middle" font-size="9.5" fill="#fbbf24">12</text>
<rect x="437" y="260" width="12" height="2" fill="#64748b"/>
<text x="443" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">13</text>
<rect x="466" y="260" width="12" height="2" fill="#64748b"/>
<text x="472" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">14</text>
<rect x="495" y="260" width="12" height="2" fill="#64748b"/>
<text x="501" y="276" text-anchor="middle" font-size="9.5" fill="#64748b">15</text>
<path d="M66 204 h116" fill="none" stroke="#fbbf24" stroke-width="1.2"/><path d="M66 200 v8 M182 200 v8" stroke="#fbbf24" stroke-width="1.2"/>
<text x="192" y="208" font-size="11" fill="#fbbf24">el espaciado da el ciclo</text>
<text x="524" y="276" font-size="9.5" fill="#64748b">resultado</text>
</svg>
<figcaption>Factorizar 15 a la manera cuántica. Los restos se repiten cada 4 pasos; la interferencia cancela todos los resultados salvo los que están igual de espaciados, y su espaciado delata el 4. Después, 7² − 1 = 48 y 7² + 1 = 50 comparten con 15 los factores 3 y 5.</figcaption>
</figure>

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

Léela desde abajo. El nivel más bajo son los acertijos famosos cuya solución no cambiaría nada fuera de las matemáticas («Numberphile sube un vídeo», por [el canal de YouTube](https://www.youtube.com/@numberphile)). Encima, los problemas del Milenio, los del millón de dólares. Después los resultados que obligan a reescribir los libros de texto, luego las cerraduras que nadie usa, luego el nivel que la tabla llama «el arreglo cuántico está roto», y arriba del todo las cerraduras sobre las que funciona todo.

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

**Nadie puede cambiar la cerradura por ti.** Un banco rota sus claves en un fin de semana. En una cadena de bloques cada dueño tiene que mover sus propias monedas con su propia clave, y las monedas de quien ha muerto, o perdió la clave, o es [Satoshi Nakamoto](https://es.wikipedia.org/wiki/Satoshi_Nakamoto), el creador desaparecido de Bitcoin, no se pueden mover.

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
