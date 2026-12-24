## Tickets laterales enlazados a T-100 (estado Triage, creados el 30-nov)

Cada ticket lleva dos campos fijos: **Origen** (quién lo pide) y **Fuente** (qué requisito escrito incumple lo observado: diseño, spec o reporte de un usuario; «ninguna» si no hay).

### T-107 (Bug) — Corregir la acción de la fila en las incidencias de precio que frenan: hoy «Ver en Avisos» en vez de «Derivar a planta»
Origen: observado por el agente al verificar T-100. Fuente: diseño B3, columna «Acción» («la acción que se puede hacer desde la fila»).
Visto al verificar T-100. Factura 4810557: las incidencias de precio INC-71 a INC-74 están en el bloque de las que frenan, pero su acción en la fila es «Ver en Avisos». La acción real, «Derivar a planta», está en la barra inferior.
Qué hay que hacer: dar en la fila la acción que corresponde, o quitar el enlace si no hay ninguna.
DoA: captura donde la fila de una incidencia de precio sin derivar ofrece la acción correcta.

### T-108 (Bug) — Decidir si un aviso que no frena tiene plazo y corregir el retraso en rojo de los posibles duplicados (INC-140, INC-31)
Origen: observado por el agente al verificar T-100; no lo ha pedido nadie. Fuente: ninguna.
Visto al verificar T-100. Los avisos que no frenan (posible duplicado) pintan plazo vencido en rojo: INC-140 marca «14 d de retraso» e INC-31 «71 d de retraso». Es una decisión de producto.
Qué hay que hacer: decidir si un aviso que no frena tiene plazo. Si no lo tiene, que no se pinte retraso. Si lo tiene, que no se muestre como alarma de algo que frena. Se plantea a Laura con la recomendación de no pintar retraso en avisos que no frenan.
DoA: la decisión escrita en el ticket y una captura de INC-140 coherente con ella.

### T-109 (Bug) — Unificar cómo se nombra la línea en la tabla de incidencias y en el correo
Origen: observado por el agente al verificar T-100. Fuente: diseño B3, columna «Código» («el mismo que en el correo»), por analogía; el diseño no fija el formato de la línea.
Visto al verificar T-100. En la columna «Línea» sale «L1» en una incidencia y «Posición 00020» en otra de la misma factura (INC-142, peso fuera de tolerancia, que va por posición del pedido). El correo de INC-142 dice «Línea 1».
Qué hay que hacer: unificar cómo se nombra la línea en la tabla y el correo.
DoA: captura de la tabla y del correo de la misma incidencia con la misma referencia.

### T-112 (Bug) — La cabecera fija «Incidencias · N activas» tapa la primera fila al desplazar
Origen: reportado por el cliente en las pruebas de aceptación (Marta, 29-nov). Fuente: reporte del cliente.
Con la pestaña desplazada, la cabecera fija tapa el código y el título de la primera fila.
Qué hay que hacer: que la cabecera no tape ninguna fila.
DoA: captura con la pestaña desplazada y la primera fila legible.
