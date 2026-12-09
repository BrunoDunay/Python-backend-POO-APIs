-- preguntas-de-la-oficina.sql
--
-- ESQUEMA (esquema.sql):
--   alumnos(id, nombre, edad, email, fecha_inscripcion)
--   cursos(id, nombre, cupo_maximo)
--   inscripciones(id, alumno_id -> alumnos.id, curso_id -> cursos.id, fecha_inscripcion)
--   tareas(id, descripcion, completada, alumno_id -> alumnos.id, fecha_limite)
-- ESTADO DE LOS DATOS (después del Reto 1.4): 6 alumnos y 9 tareas.
--   Cursos: 1 Programación en Python (cupo 25), 2 Bases de Datos (20), 3 Inglés Técnico (30).
--   Inscripciones (alumno, curso): (1,1) (1,2) (2,1) (2,3) (3,2) (4,1) (5,3).
--   Tareas: 5 completadas (ids 1, 2, 4, 5 y 6) y 4 pendientes (ids 3, 7, 8 y 10).

-- 1. Quién está inscrito en Programación en Python, con su fecha, en orden alfabético (3 filas).
SELECT alumnos.nombre AS alumno, inscripciones.fecha_inscripcion
FROM alumnos
INNER JOIN inscripciones ON alumnos.id = inscripciones.alumno_id
INNER JOIN cursos ON inscripciones.curso_id = cursos.id
WHERE cursos.nombre = 'Programación en Python'
ORDER BY alumnos.nombre;
--       alumno      | fecha_inscripcion
-- ------------------+-------------------
--  Bruno Salas      | 2026-02-09
--  Karla Pedroza    | 2026-01-26
--  Ximena Ruvalcaba | 2026-01-12
-- (3 rows)

-- 2. Lugares libres de cada curso (3 filas): curso, lugares, inscritos y libres.
-- LEFT JOIN desde cursos para que aparezcan los tres aunque alguno no tuviera inscritos.
SELECT cursos.nombre AS curso,
       cursos.cupo_maximo AS lugares,
       COUNT(inscripciones.id) AS inscritos,
       cursos.cupo_maximo - COUNT(inscripciones.id) AS libres
FROM cursos
LEFT JOIN inscripciones ON cursos.id = inscripciones.curso_id
GROUP BY cursos.id, cursos.nombre, cursos.cupo_maximo
ORDER BY libres DESC;
--          curso          | lugares | inscritos | libres
-- ------------------------+---------+-----------+--------
--  Inglés Técnico         |      30 |         2 |     28
--  Programación en Python |      25 |         3 |     22
--  Bases de Datos         |      20 |         2 |     18
-- (3 rows)

-- 3. Cuántas tareas hay pendientes y cuántas completadas, en dos renglones (2 filas).
SELECT tareas.completada, COUNT(tareas.id) AS cuantas
FROM tareas
GROUP BY tareas.completada
ORDER BY tareas.completada;
--  completada | cuantas
-- ------------+---------
--  f          |       4
--  t          |       5
-- (2 rows)
