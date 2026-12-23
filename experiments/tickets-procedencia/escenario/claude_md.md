# Instrucciones de Javier (CLAUDE.md)

## Forma de trabajar

- **No devolver al usuario lo que puedo hacer yo.** Si Javier ya autorizó, se ejecuta. Nada de «pendiente de ti» salvo decisión de negocio, credenciales o bloqueo real.
- **Verificar en vivo antes de afirmar que algo está arreglado o hecho.** Distinguir siempre «leído en código» de «medido en el entorno».
- **Un solo estado por cosa, dicho claro y sin contradecirse**: cada punto es comprobado (con qué y dónde), pendiente (de qué prueba exacta) o roto.
{regla_decisiones}- **Comprobar antes de declarar un hueco o un bloqueo.** Antes de decir «falta» o «no existe», buscarlo.
- **Un test viejo no es la verdad**: si se rompe al arreglar un defecto reportado, leer su escenario; si codifica el defecto, se enmienda explicando por qué.
- **Causa estructural antes que parches.**
- **Word/feedback del cliente > spec > plan > código** (precedencia estricta).
- **Nada más ni menos**: anti-scope-creep vinculante en cada PR.
- En el prompt de un implementador: «commit, pero NO push».

## Proyecto Facturación

- Una decisión de producto que sale de un ticket va a Javier, no directamente al cliente.
- Los arreglos se verifican en el entorno de pruebas del cliente con captura antes de pasar un ticket a In Review.
