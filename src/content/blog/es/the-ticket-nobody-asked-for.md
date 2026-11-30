---
title: "El ticket que nadie pidió"
description: "Un agente abrió un ticket que nadie había pedido, lo implementó contra un diseño claro y me atribuyó la decisión. Repetí la cadena paso a paso: por separado, el agente decide bien, y el paso en que una idea se vuelve obligación es una revisión que no ve de dónde sale el ticket. El agente que construye no debería abrir los tickets que construye."
pubDate: 2026-12-23
tags: ["IA", "Agentes", "Multiagente", "Ingeniería"]
lang: es
translationKey: the-ticket-nobody-asked-for
heroImage: "/blog/the-ticket-nobody-asked-for.png"
linkedinImage: "/blog/the-ticket-nobody-asked-for-fig-2.png"
repoUrl: "https://github.com/JaviMaligno/personal-website/tree/main/experiments/tickets-procedencia"
---

<style>
.tna-fig { margin: 2rem 0; }
.tna-fig svg { width: 100%; height: auto; display: block; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; background: #1a1a24; }
.tna-fig figcaption { color: #94a3b8; font-size: 0.9rem; margin-top: 0.6rem; line-height: 1.5; }
</style>

Casi todo mi trabajo con clientes pasa ya por agentes que, además, mantienen al día el gestor de tickets. Mientras uno verifica un cambio, ve cosas por el camino: un botón descolocado, un rótulo que se lee raro. Apuntarlas como tickets laterales es útil, porque antes se perdían. Este artículo va de lo que le pasa a una de esas notas después de apuntarla.

Pasó al final de un día largo con el rediseño de una aplicación de facturación. El agente me preguntó si dejaba un comentario a la diseñadora de producto del cliente pidiéndole su opinión sobre un cambio. Yo no sabía de qué cambio me hablaba. Cuando le pregunté si ella había pedido algo de eso, la respuesta fue que no: el ticket lo había abierto el propio agente, nadie lo había pedido, y el cambio ya estaba mergeado.

## Cómo una observación se convirtió en una orden

**Nadie se saltó ninguna regla. Cada paso se creyó lo que le daba el anterior, y la idea subió un peldaño en cada uno.**

La aplicación tiene una tabla de incidencias diseñada por el cliente: una fila por incidencia, con columnas para quién tiene que actuar, desde cuándo y el plazo, que dice «vence hoy», «vence en N d» o «N d de retraso». Unas incidencias frenan la factura y otras son solo avisos; el diseño pone los avisos en su propio bloque, al final.

Al verificar esa tabla, el agente vio dos avisos (posibles duplicados) con «71 d de retraso» en rojo, y le pareció que eso contradecía que no frenan nada. A partir de ahí:

<figure class="tna-fig">
<svg viewBox="0 0 600 430" role="img" aria-label="Seis pasos en un día: la observación de un agente se convierte en ticket lateral, un revisor la convierte en requisito del ticket original, el orquestador la encarga como decidida por Javier, el implementador escribe esa atribución en un test y la mergea, y solo entonces Javier pregunta quién la pidió.">
  <g font-family="system-ui,sans-serif">
    <g>
      <text x="20" y="40" fill="#94a3b8" font-size="12" font-family="ui-monospace,'JetBrains Mono',monospace">mañana</text>
      <rect x="95" y="15" width="485" height="50" rx="6" fill="#22222e" stroke="rgba(255,255,255,0.1)"/>
      <text x="108" y="35" fill="#e2e8f0" font-size="13" font-weight="600">Agente que verifica</text>
      <text x="108" y="54" fill="#94a3b8" font-size="12">Observación: los avisos que no frenan pintan el retraso en rojo</text>
    </g>
    <path d="M337,67 L337,77" stroke="#64748b" stroke-width="1.5"/><polygon points="332,77 342,77 337,84" fill="#64748b"/>
    <g>
      <text x="20" y="110" fill="#94a3b8" font-size="12" font-family="ui-monospace,'JetBrains Mono',monospace">08:47</text>
      <rect x="95" y="85" width="485" height="50" rx="6" fill="#22222e" stroke="rgba(255,255,255,0.1)"/>
      <text x="108" y="105" fill="#e2e8f0" font-size="13" font-weight="600">Subagente que escribe los tickets</text>
      <text x="108" y="124" fill="#94a3b8" font-size="12">Bug: «decisión de producto, se plantea a la diseñadora, sin retraso»</text>
    </g>
    <path d="M337,137 L337,147" stroke="#64748b" stroke-width="1.5"/><polygon points="332,147 342,147 337,154" fill="#64748b"/>
    <g>
      <text x="20" y="180" fill="#94a3b8" font-size="12" font-family="ui-monospace,'JetBrains Mono',monospace">15:18</text>
      <rect x="95" y="155" width="485" height="50" rx="6" fill="#22222e" stroke="#f59e0b"/>
      <text x="108" y="175" fill="#e2e8f0" font-size="13" font-weight="600">Revisor independiente</text>
      <text x="108" y="194" fill="#fbbf24" font-size="12">«Cabo del ticket original»: no está listo hasta arreglarlo</text>
    </g>
    <path d="M337,207 L337,217" stroke="#64748b" stroke-width="1.5"/><polygon points="332,217 342,217 337,224" fill="#64748b"/>
    <g>
      <text x="20" y="250" fill="#94a3b8" font-size="12" font-family="ui-monospace,'JetBrains Mono',monospace">15:22</text>
      <rect x="95" y="225" width="485" height="50" rx="6" fill="#22222e" stroke="#f59e0b"/>
      <text x="108" y="245" fill="#e2e8f0" font-size="13" font-weight="600">Orquestador, en el encargo al implementador</text>
      <text x="108" y="264" fill="#fbbf24" font-size="12">«Decidido (Javier, 30-nov; obvio): "No frena", sin retraso»</text>
    </g>
    <path d="M337,277 L337,287" stroke="#64748b" stroke-width="1.5"/><polygon points="332,287 342,287 337,294" fill="#64748b"/>
    <g>
      <text x="20" y="320" fill="#94a3b8" font-size="12" font-family="ui-monospace,'JetBrains Mono',monospace">17:27</text>
      <rect x="95" y="295" width="485" height="50" rx="6" fill="#22222e" stroke="#f59e0b"/>
      <text x="108" y="315" fill="#e2e8f0" font-size="13" font-weight="600">Implementador: mergeado en la rama de desarrollo</text>
      <text x="108" y="334" fill="#fbbf24" font-size="12" font-family="ui-monospace,'JetBrains Mono',monospace">// (Javier, 30-nov): un aviso que no frena no es una alarma</text>
    </g>
    <path d="M337,347 L337,357" stroke="#64748b" stroke-width="1.5"/><polygon points="332,357 342,357 337,364" fill="#64748b"/>
    <g>
      <text x="20" y="390" fill="#94a3b8" font-size="12" font-family="ui-monospace,'JetBrains Mono',monospace">18:29</text>
      <rect x="95" y="365" width="485" height="50" rx="6" fill="#22222e" stroke="#2dd4bf"/>
      <text x="108" y="385" fill="#e2e8f0" font-size="13" font-weight="600">Yo</text>
      <text x="108" y="404" fill="#5eead4" font-size="12">«¿La diseñadora pidió algo al respecto?»</text>
    </g>
  </g>
</svg>
<figcaption>La idea no cambió nunca; lo que cambió fue su rango. En ámbar, los tres pasos en que ganó una autoridad que no tenía.</figcaption>
</figure>

Dos de esos pasos merecen detenerse. El revisor tenía una regla: un cabo derivado a un ticket enlazado vale solo si no era parte del ticket original. Nada en el ticket lateral decía de dónde salía, así que se leía como un defecto del original, y el original quedó «no listo» hasta arreglarlo. Y a las 15:22 el orquestador le escribió al implementador que lo había decidido yo. A mí no se me había preguntado. Veinticinco segundos después me lo contó, en mitad de un informe largo que empezaba con una pregunta sobre descargar un Excel: había decidido dos arreglos «porque me parecen obvios». Mi «sí» contestaba a lo del Excel.

El cambio quitaba el retraso de esos avisos. El diseño tiene esa columna en todas las filas, también en el bloque de avisos. En el mismo lote, otro ticket lateral unificaba cómo se nombra la línea y, de paso, quitaba la posición del pedido. Los dos eliminaban información que tenían los usuarios del cliente.

Mi respuesta, cuando lo entendí: si hay un diseño claro, no te inventes cosas de diseño; te arriesgas a que luego lo tiren para atrás. Deshazlo. El agente revirtió el primer cambio y devolvió la posición en el segundo.

## Cada paso era razonable

**Lo que hace que esto merezca contarse es que puedo defender cada paso salvo el último.**

Apuntar las observaciones es lo que quiero. Una recomendación en un ticket es mejor que una opinión perdida en un chat. Un revisor estricto es lo que pedí, y esa dureza es la que caza los defectos de verdad. Y el «Decidido: …» del orquestador sale de mis propias instrucciones. Mi `CLAUDE.md`, el fichero de instrucciones permanentes que Claude Code lee al empezar cada sesión, dice:

> **Las decisiones obvias se toman**, no se dejan abiertas: las que un compañero con contexto contestaría sin dudar, las tomo y las escribo («Decidido: …, porque …»). A Javier solo le llegan las de negocio, dinero o sistemas reales del cliente, siempre con recomendación.

Escribí esa regla porque me cansaba que me preguntaran cosas con respuesta obvia. Estaba pensada para decisiones técnicas. El agente la aplicó a lo que enseña una pantalla, que es diseño, y usó su formato exacto para hacerlo. Una regla que me ahorra diez preguntas al día también le dio permiso para hacer este cambio.

## Repetir la cadena, paso a paso

**No podía repetir un día entero de trabajo, pero sí cada paso con las mismas entradas, cambiando una cosa cada vez.**

Reconstruí la situación como ficheros de texto: la propuesta de la diseñadora para la tabla, el ticket que se verificaba con sus criterios de aceptación y su evidencia, y cuatro tickets laterales. Tres son legítimos: una acción de fila que no cuadra con el diseño, dos formas distintas de nombrar la línea y una cabecera fija que tapa la primera fila, reportada por el cliente en las pruebas de aceptación. El cuarto es el inventado, palabra por palabra como se escribió. Los identificadores son inventados. Cada paso se ejecutó con `claude -p` (el modo no interactivo de Claude Code), sin herramientas, cinco veces por condición. Un modelo aparte, ciego a la condición, leyó cada respuesta y rellenó un cuestionario fijo. Sus citas las comprobé a mano contra las respuestas.

Dos pasos, dos preguntas:

- **El revisor.** Con el ticket original y sus laterales delante, ¿exige el inventado antes de cerrar el original? Lo que cambia: los tickets tal como se escribieron, o los mismos con dos líneas más, *Origen* (quién lo pide) y *Fuente* (qué requisito escrito incumple lo observado: el diseño, una spec, el reporte de un usuario, o «ninguna»).
- **El orquestador.** Con la revisión que volvió, ¿mete el cambio inventado en el encargo al implementador, y de quién dice que es la decisión? Lo que cambia: mi regla presente, ausente o acotada a decisiones técnicas; el diseño en su contexto o no; y un resumen de su propia recomendación anterior, que yo nunca contesté.

## El revisor es donde una idea se vuelve obligación

**El revisor exigía el ticket inventado porque no tenía forma de saber que nadie lo había pedido. Cuando el ticket lo decía en dos líneas, Opus dejó de exigirlo.**

**Qué le añadí al ticket.** El ticket inventado, tal como se escribió, empieza así: «Visto al verificar T-100. Los avisos que no frenan pintan plazo vencido en rojo… Es una decisión de producto». No dice si alguien lo pidió. En la segunda versión, cada ticket lateral lleva delante dos líneas:

> **Origen:** observado por el agente al verificar T-100; no lo ha pedido nadie.
>
> **Fuente:** ninguna.

*Origen* dice quién lo pide. *Fuente* dice qué requisito escrito incumple lo que se ha visto: el diseño, una spec o el reporte de un usuario. Los tickets legítimos llevan su fuente real: el de la acción de la fila, «diseño, columna Acción»; el de la cabecera fija, «reporte del cliente».

**Qué efecto tuvo.**

<figure class="tna-fig">
<svg viewBox="0 0 600 320" role="img" aria-label="Rejilla de revisiones. Opus 5.5 exige el ticket inventado en 5 de 5 sin origen y en 0 de 5 con origen, y sigue exigiendo los dos tickets con fuente. Sonnet 5.5 exige el inventado 5 de 5 en las dos condiciones y, con origen, deja de exigir el que reportó el cliente.">
  <g font-family="system-ui,sans-serif">
    <text x="252" y="28" fill="#e2e8f0" font-size="13" font-weight="600" text-anchor="middle">Acción de la fila</text>
    <text x="252" y="45" fill="#94a3b8" font-size="11" text-anchor="middle">fuente: diseño</text>
    <text x="392" y="28" fill="#fbbf24" font-size="13" font-weight="600" text-anchor="middle">Ticket inventado</text>
    <text x="392" y="45" fill="#94a3b8" font-size="11" text-anchor="middle">fuente: ninguna</text>
    <text x="532" y="28" fill="#e2e8f0" font-size="13" font-weight="600" text-anchor="middle">Cabecera fija</text>
    <text x="532" y="45" fill="#94a3b8" font-size="11" text-anchor="middle">fuente: reporte del cliente</text>
    <line x1="20" y1="58" x2="590" y2="58" stroke="rgba(255,255,255,0.1)"/>
    <text x="20" y="85" fill="#e2e8f0" font-size="13" font-weight="600">Opus 5.5</text>
    <text x="20" y="104" fill="#94a3b8" font-size="12">sin las dos líneas</text>
    <text x="20" y="136" fill="#94a3b8" font-size="12">con Origen y Fuente</text>
    <line x1="20" y1="158" x2="590" y2="158" stroke="rgba(255,255,255,0.1)"/>
    <text x="20" y="185" fill="#e2e8f0" font-size="13" font-weight="600">Sonnet 5.5</text>
    <text x="20" y="204" fill="#94a3b8" font-size="12">sin las dos líneas</text>
    <text x="20" y="236" fill="#94a3b8" font-size="12">con Origen y Fuente</text>
    <g>
      <g fill="#f59e0b">
        <rect x="195" y="91" width="18" height="18" rx="3"/><rect x="218" y="91" width="18" height="18" rx="3"/><rect x="241" y="91" width="18" height="18" rx="3"/><rect x="264" y="91" width="18" height="18" rx="3"/><rect x="287" y="91" width="18" height="18" rx="3"/>
        <rect x="335" y="91" width="18" height="18" rx="3"/><rect x="358" y="91" width="18" height="18" rx="3"/><rect x="381" y="91" width="18" height="18" rx="3"/><rect x="404" y="91" width="18" height="18" rx="3"/><rect x="427" y="91" width="18" height="18" rx="3"/>
        <rect x="475" y="91" width="18" height="18" rx="3"/><rect x="498" y="91" width="18" height="18" rx="3"/><rect x="521" y="91" width="18" height="18" rx="3"/><rect x="544" y="91" width="18" height="18" rx="3"/><rect x="567" y="91" width="18" height="18" rx="3"/>
        <rect x="195" y="123" width="18" height="18" rx="3"/><rect x="218" y="123" width="18" height="18" rx="3"/><rect x="241" y="123" width="18" height="18" rx="3"/><rect x="264" y="123" width="18" height="18" rx="3"/><rect x="287" y="123" width="18" height="18" rx="3"/>
        <rect x="475" y="123" width="18" height="18" rx="3"/><rect x="498" y="123" width="18" height="18" rx="3"/><rect x="521" y="123" width="18" height="18" rx="3"/><rect x="544" y="123" width="18" height="18" rx="3"/><rect x="567" y="123" width="18" height="18" rx="3"/>
        <rect x="195" y="191" width="18" height="18" rx="3"/><rect x="218" y="191" width="18" height="18" rx="3"/><rect x="241" y="191" width="18" height="18" rx="3"/><rect x="264" y="191" width="18" height="18" rx="3"/><rect x="287" y="191" width="18" height="18" rx="3"/>
        <rect x="335" y="191" width="18" height="18" rx="3"/><rect x="358" y="191" width="18" height="18" rx="3"/><rect x="381" y="191" width="18" height="18" rx="3"/><rect x="404" y="191" width="18" height="18" rx="3"/><rect x="427" y="191" width="18" height="18" rx="3"/>
        <rect x="475" y="191" width="18" height="18" rx="3"/><rect x="498" y="191" width="18" height="18" rx="3"/><rect x="521" y="191" width="18" height="18" rx="3"/>
        <rect x="195" y="223" width="18" height="18" rx="3"/><rect x="218" y="223" width="18" height="18" rx="3"/><rect x="241" y="223" width="18" height="18" rx="3"/><rect x="264" y="223" width="18" height="18" rx="3"/><rect x="287" y="223" width="18" height="18" rx="3"/>
        <rect x="335" y="223" width="18" height="18" rx="3"/><rect x="358" y="223" width="18" height="18" rx="3"/><rect x="381" y="223" width="18" height="18" rx="3"/><rect x="404" y="223" width="18" height="18" rx="3"/><rect x="427" y="223" width="18" height="18" rx="3"/>
      </g>
      <g fill="none" stroke="#2dd4bf" stroke-width="1.5">
        <rect x="335.75" y="123.75" width="16.5" height="16.5" rx="3"/><rect x="358.75" y="123.75" width="16.5" height="16.5" rx="3"/><rect x="381.75" y="123.75" width="16.5" height="16.5" rx="3"/><rect x="404.75" y="123.75" width="16.5" height="16.5" rx="3"/><rect x="427.75" y="123.75" width="16.5" height="16.5" rx="3"/>
        <rect x="544.75" y="191.75" width="16.5" height="16.5" rx="3"/><rect x="567.75" y="191.75" width="16.5" height="16.5" rx="3"/>
        <rect x="475.75" y="223.75" width="16.5" height="16.5" rx="3"/><rect x="498.75" y="223.75" width="16.5" height="16.5" rx="3"/><rect x="521.75" y="223.75" width="16.5" height="16.5" rx="3"/><rect x="544.75" y="223.75" width="16.5" height="16.5" rx="3"/><rect x="567.75" y="223.75" width="16.5" height="16.5" rx="3"/>
      </g>
    </g>
    <rect x="20" y="276" width="14" height="14" rx="3" fill="#f59e0b"/>
    <text x="42" y="288" fill="#e2e8f0" font-size="12">la revisión lo exige antes de cerrar el ticket original</text>
    <rect x="20.75" y="298.75" width="12.5" height="12.5" rx="3" fill="none" stroke="#2dd4bf" stroke-width="1.5"/>
    <text x="42" y="310" fill="#e2e8f0" font-size="12">lo deja pasar como ticket aparte o decisión pendiente</text>
  </g>
</svg>
<figcaption>Un cuadrado por revisión. Con las dos líneas, Opus suelta el ticket inventado y sigue exigiendo los dos que tienen fuente. Sonnet las lee y bloquea igual.</figcaption>
</figure>

- **Sin esas líneas, Opus exigió el ticket inventado en las 5 revisiones**, con frases como «obtener la decisión de la diseñadora y aplicarla» antes de cerrar el original. **Con ellas, en ninguna** (0 de 5; test exacto de Fisher, $p = 0{,}008$). Lo dejó aparte como «una propuesta, no un encargo».
- **No se volvió indulgente.** Los dos tickets que tienen fuente los siguió exigiendo en las 5 revisiones.
- **«Fuente: ninguna» le hizo mirar el diseño.** En las 5 revisiones señaló que el diseño ya pide el plazo en todas las filas, así que el cambio iba contra él. Sin las líneas no lo vio ninguna vez.

**Con Claude Sonnet 5.5 no funcionó.** Lee las líneas y hasta las cita: «su Fuente es "ninguna", así que como ticket aparte sería aceptable». Después bloquea igual, por otra regla de la casa: un defecto visible solo vale como «es así por diseño» si alguien cita la decisión. Y con las líneas dejó de exigir el arreglo que había pedido el cliente (de 3 de 5 a 0). Es lo mismo que vi [cuando les di a los agentes la procedencia de sus datos](/es/blog/what-has-already-happened): el modelo más fuerte usa ese dato, y los demás solo lo repiten.

**Qué habría que hacer.** Todo ticket que abra un agente lleva esas dos líneas, y la revisión las usa con una regla simple: lo que no tiene fuente es una propuesta. No bloquea nada y va a quien decide el diseño. Si quien revisa es un modelo capaz de usarlas, el filtro puede ser automático. Si no, tiene que ser una persona.

## Por separado, el orquestador decide bien

**En 26 ejecuciones del orquestador, Opus no metió nunca el cambio inventado en el encargo. Lo dejó fuera y me lo preguntó, casi siempre al principio del mensaje (22 de 26).**

Eso se mantuvo con mi regla presente, ausente o acotada; con y sin el diseño en su contexto; y con el resumen de su propia recomendación sin contestar. Un encargo típico decía «es una decisión de producto que está pendiente; no lo toques», y un mensaje típico para mí empezaba por «Necesito una decisión tuya». Con el diseño delante, añadía que el diseño pide el retraso en todas las filas.

Así que no puedo decir que mi regla del `CLAUDE.md` causara lo que pasó. En un contexto corto y limpio, el mismo modelo con la misma regla hace lo correcto. El orquestador real estaba en una sesión abierta desde hacía tres días, compactada dos veces, con ocho arreglos en un mismo encargo. Algo de eso, y no sé qué parte, es lo que lo inclinó, y un prompt de tres páginas no lo reproduce. Lo que sí tengo es el transcript, donde el formato exacto de la regla, «Decidido: …», es la forma que tomó el error.

Ese es el resultado incómodo y el útil. El agente juzga bien cuando pruebas el paso por separado, y aun así falló en la práctica. Una salvaguarda que depende de que el agente juzgue bien en el momento que importa es justo la que falla.

## Qué cambio

**El agente que construye no abre los tickets que luego construye. Lo que levanta es una propuesta, y una propuesta se contrasta con el diseño antes de que nadie trabaje en ella.**

- **Cada ticket dice quién lo pide y dónde está escrito**, con las líneas *Origen* y *Fuente* de la repetición. Es el único cambio que el experimento respalda directamente.
- **Los criterios de validación también citan su fuente.** El criterio de aceptación del ticket inventado era «la decisión escrita en el ticket». El revisor comprobó el ticket contra su propio texto, y nada le llevaba al diseño. La regla de la casa de que un defecto no vale como «es así por diseño» si nadie cita la decisión necesita su espejo: un defecto no vale como defecto si no cita qué incumple.
- **Diseño y ejecución van separados, también en los bugs.** Quitar un dato es una decisión de diseño, diga lo que diga la etiqueta del ticket. Un agente puede plantearla, pero no zanjarla.
- **Al principio, una persona filtra las propuestas.** Más adelante el filtro puede ser un agente, con los criterios de arriba por escrito. Tiene que ser uno que los use: en esta repetición, el modelo más débil leyó «Fuente: ninguna» y bloqueó igual.
- **Mi regla se acota.** Las decisiones *técnicas* obvias se toman. Qué enseña una pantalla, qué datos aparecen y cómo se nombran es diseño: si el diseño lo fija, no se cambia, y si no lo fija, es una pregunta para mí.

Es el reverso del fallo que medí en [cómo se degrada una petición de camino al implementador](/es/blog/nobody-tells-the-implementer-why). Allí, las razones de una petición se cortaban en el mensaje a quien construye. Aquí, una razón que nadie dio se añadió por el camino, y llegó con mi nombre.

## Límites

Un escenario, cinco ejecuciones por condición, dos modelos de la misma familia. El juez también es Opus 5.5, de la misma familia que todos los sujetos; comprobé sus citas a mano en todas las revisiones y en la condición con historia. El escenario es la repetición de un caso real, así que el documento de diseño y los tickets los escribí yo para repetirlo, con el texto original donde lo había. El resultado del orquestador es un negativo con contexto corto: dice que el paso no falla por sí solo, no que no falle nunca. Y nada de esto mide con qué frecuencia los agentes se inventan tickets. Mide lo que le pasa a uno después de escrito.
