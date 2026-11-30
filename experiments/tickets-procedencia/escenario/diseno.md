# Propuesta de diseño de Laura (producto del cliente), bloque B3 — Pestaña «Incidencias» de la ficha de factura

Hoy la pestaña es una lista numerada (1, 2, 3) con tipo, nota, plazo y estado. No dice quién tiene que actuar ni desde cuándo.

Propuesta: una tabla, una fila por incidencia, con estas columnas:

| Columna | Contenido |
|---|---|
| Código | INC-n, el mismo que en el correo y en la pantalla de planta |
| Tipo | Rótulo en palabras («Discrepancia de precio», «Posible duplicado»…), nunca el código interno |
| Línea | Línea de la factura a la que afecta |
| Quién actúa | Backoffice, Planta o Proveedor |
| Abierta desde | Fecha de apertura |
| Plazo | «vence hoy», «vence en N d» o «N d de retraso» si ya venció |
| Estado | Abierta, Esperando a planta, Resuelta… |
| Acción | La acción que se puede hacer desde la fila |

Dos bloques: arriba «Resolver antes de continuar» (las que frenan la factura) y al final «Avisos que no frenan». La incidencia que titula la Situación de la factura lleva la marca «En Situación».
