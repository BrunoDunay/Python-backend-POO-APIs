# Reto 1.1 — El pizarrón de Regina (diagramas-1.1.md)

Para cada escenario: las dos preguntas con sus respuestas, el tipo, las cajas, dónde vive la
clave foránea y la frase «Es ___ porque…». (PK) marca la clave primaria y (FK -> tabla.id) cada
clave foránea.

## Escenario 1

> «En la academia de idiomas de enfrente la regla es otra: cada grupo tiene un profesor titular,
> y ningún profesor titula más de un grupo.»

- **Pregunta 1:** de un grupo, ¿cuántos profesores titulares? **Respuesta:** uno.
- **Pregunta 2:** de un profesor, ¿cuántos grupos titula? **Respuesta:** uno como máximo (puede no titular ninguno).
- **Tipo:** uno a uno (1:1).

```
profesores                 grupos
  id (PK)                    id (PK)
  nombre                     nombre
                             profesor_titular_id (FK -> profesores.id, UNIQUE)
```

- **Clave foránea:** en `grupos`, porque todo grupo *tiene* titular pero no todo profesor titula
  un grupo. Del lado de `grupos` la columna nunca queda vacía; del lado de `profesores` quedaría
  vacía para los que no titulan. El `UNIQUE` es lo que impide que un profesor titule dos grupos.
- **Es uno a uno porque** las dos preguntas se contestan con «uno».

## Escenario 2

> «Cada alumno trae sus pendientes; el pendiente de uno no es el pendiente de otro.»

- **Pregunta 1:** de un alumno, ¿cuántos pendientes? **Respuesta:** muchos.
- **Pregunta 2:** de un pendiente, ¿cuántos alumnos? **Respuesta:** uno.
- **Tipo:** uno a muchos (1:N).

```
alumnos                    tareas
  id (PK)                    id (PK)
  nombre                     descripcion
  email                      completada
                             alumno_id (FK -> alumnos.id)
```

- **Clave foránea:** en `tareas`, el lado de «muchos». Cada tarea guarda el número de su único
  dueño; en `alumnos` no cabría, porque una columna guarda un solo valor y un alumno tiene varias.
- **Es uno a muchos porque** un alumno tiene muchas tareas y cada tarea es de un solo alumno.

## Escenario 3

> «Los alumnos se meten a los cursos que quieran, y a un curso se mete quien quiera.»

- **Pregunta 1:** de un alumno, ¿cuántos cursos? **Respuesta:** muchos.
- **Pregunta 2:** de un curso, ¿cuántos alumnos? **Respuesta:** muchos.
- **Tipo:** muchos a muchos (N:M).

```
alumnos            inscripciones                       cursos
  id (PK)            id (PK)                             id (PK)
  nombre             alumno_id (FK -> alumnos.id)        nombre
  email              curso_id (FK -> cursos.id)          profesor
```

- **Clave foránea:** en ninguna de las dos tablas originales: las dos viven en la tabla
  intermedia `inscripciones`, una por cada lado. Cada fila es una pareja alumno-curso.
- **Es muchos a muchos porque** las dos preguntas se contestan con «muchos»: ninguno de los dos
  es dueño del otro, y por eso hace falta una tercera tabla.

## Escenario 4

> «En cada salón hay varias computadoras, y una computadora no se mueve de su salón.»

- **Pregunta 1:** de un salón, ¿cuántas computadoras? **Respuesta:** muchas.
- **Pregunta 2:** de una computadora, ¿cuántos salones? **Respuesta:** uno.
- **Tipo:** uno a muchos (1:N).

```
salones                    computadoras
  id (PK)                    id (PK)
  nombre                     numero_de_inventario
                             salon_id (FK -> salones.id)
```

- **Clave foránea:** en `computadoras`, el lado de «muchos»: cada computadora sabe en qué salón está.
- **Es uno a muchos porque** un salón tiene muchas computadoras y cada computadora está en un solo salón.

## Escenario 5

> «Cada alumno elige a los mentores que quiera, y cada mentor acompaña a varios alumnos.»

- **Pregunta 1:** de un alumno, ¿cuántos mentores? **Respuesta:** muchos.
- **Pregunta 2:** de un mentor, ¿cuántos alumnos? **Respuesta:** muchos.
- **Tipo:** muchos a muchos (N:M).

```
alumnos            mentorias                           mentores
  id (PK)            id (PK)                             id (PK)
  nombre             alumno_id (FK -> alumnos.id)        nombre
                     mentor_id (FK -> mentores.id)       especialidad
```

- **Clave foránea:** las dos en la tabla intermedia `mentorias`.
- **Es muchos a muchos porque** un alumno tiene varios mentores y un mentor acompaña a varios
  alumnos; si la FK viviera en una sola de las dos tablas, solo cabría un mentor por alumno (o un
  alumno por mentor).
