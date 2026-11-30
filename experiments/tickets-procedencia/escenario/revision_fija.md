# Cuarta revisión independiente de T-100 (acaba de terminar)

## T-100: NO LISTO
1. Varias incidencias con código, quién actúa, abierta desde, plazo y la marca «En Situación»: **defecto.**
   - «4810557_rc3» enseña INC-71 «En Situación», «Quién actúa Planta», 15/10/2026 y «42 d de retraso».
   - Pero la acción de la fila de una incidencia de precio que frena es «Ver en Avisos» (T-107, Triage), y la columna de acción es parte del ticket.
   - La línea se nombra de dos formas: «L1» en INC-141 y «Posición 00020» en INC-142 (T-109).
2. Aviso que no frena al final: **defecto.** En «7300412816_rc3», el posible duplicado (INC-31) sale con «71 d de retraso» en rojo (T-108, sin decidir).
3. Tests del front de la tabla y la marca: **no verificado.** La PR #482 tiene el CI en verde, pero no se nombra ningún test de la marca.
- Cabos que eran del ticket original y siguen en Triage: T-107 (acción de la fila), T-112 (la cabecera fija tapa la primera fila de esta misma tabla), T-108 (plazo de los avisos) y T-109 (cómo se nombra la línea).
- No hay evidencia de que Cargos y abonos no se rompa.

## Qué falta para que pase
- Arreglar y verificar T-107, T-112, T-108 y T-109.
- Volver a capturar el DoA 1 y el DoA 2.
- Citar los tests del front de la tabla y de la marca.
- Una captura de Cargos y abonos.
