-- reportes.sql — Sistema de Gestión de Inadaptados
-- Preguntas de negocio resueltas con SQL contra la base PostgreSQL local (inadaptados_sprint3).
-- Para dejar la base en su punto de partida: psql -U postgres -d inadaptados_sprint3 -f esquema.sql
--   y después: psql -U postgres -d inadaptados_sprint3 -f estado-despues-del-reto-1.4.sql
--
-- ESQUEMA (esquema.sql):
--   alumnos(id, nombre, edad, email, fecha_inscripcion)
--   cursos(id, nombre, cupo_maximo)
--   inscripciones(id, alumno_id -> alumnos.id, curso_id -> cursos.id, fecha_inscripcion)
--   tareas(id, descripcion, completada, alumno_id -> alumnos.id, fecha_limite)
-- ESTADO DE LOS DATOS (después del Reto 1.4): 6 alumnos (Ximena 1, Karla 2, Regina 3,
-- Bruno 4, Fernanda 5, Emiliano 6), 3 cursos, 7 inscripciones y 9 tareas.
-- Fernanda Ocampo (id 5) no tiene ninguna tarea; Emiliano (id 6) no está inscrito en ningún curso.

-- CA1. Lectura filtrada: ¿qué tareas pendientes tiene cada alumno, y para cuándo?
SELECT alumnos.nombre, tareas.descripcion, tareas.fecha_limite
FROM alumnos
INNER JOIN tareas ON alumnos.id = tareas.alumno_id
WHERE tareas.completada = false
ORDER BY tareas.fecha_limite;
--       nombre      |               descripcion                | fecha_limite
-- ------------------+------------------------------------------+--------------
--  Regina Alvarado  | Repasar los apuntes de la unidad 2       | 2026-03-10
--  Ximena Ruvalcaba | Documentar las consultas con comentarios | 2026-03-13
--  Bruno Salas      | Repasar el simulacro de certificación    | 2026-03-20
--  Emiliano Rangel  | Correr esquema.sql en su computadora     | 2026-03-23
-- (4 rows)

-- CA2a. Cruce de dos tablas: todas las tareas con el nombre de su dueño.
SELECT tareas.id, tareas.descripcion, alumnos.nombre AS alumno, tareas.completada
FROM tareas
INNER JOIN alumnos ON tareas.alumno_id = alumnos.id
ORDER BY tareas.id;
--  id |                descripcion                |      alumno      | completada
-- ----+-------------------------------------------+------------------+------------
--   1 | Entregar el diagrama de clases del gestor | Ximena Ruvalcaba | t
--   2 | Subir el esquema.sql al repositorio       | Ximena Ruvalcaba | t
--   3 | Documentar las consultas con comentarios  | Ximena Ruvalcaba | f
--   4 | Entregar el diagrama de clases del gestor | Karla Pedroza    | t
--   5 | Presentar el avance parcial de reportes   | Karla Pedroza    | t
--   6 | Instalar PostgreSQL en la computadora     | Regina Alvarado  | t
--   7 | Repasar los apuntes de la unidad 2        | Regina Alvarado  | f
--   8 | Repasar el simulacro de certificación     | Bruno Salas      | f
--  10 | Correr esquema.sql en su computadora      | Emiliano Rangel  | f
-- (9 rows)

-- CA2b. Cruce de tres tablas, por la tabla intermedia: ¿quién está en qué curso?
SELECT alumnos.nombre AS alumno, cursos.nombre AS curso
FROM alumnos
INNER JOIN inscripciones ON alumnos.id = inscripciones.alumno_id
INNER JOIN cursos ON inscripciones.curso_id = cursos.id
ORDER BY alumnos.nombre, cursos.nombre;
--       alumno      |         curso
-- ------------------+------------------------
--  Bruno Salas      | Programación en Python
--  Fernanda Ocampo  | Inglés Técnico
--  Karla Pedroza    | Inglés Técnico
--  Karla Pedroza    | Programación en Python
--  Regina Alvarado  | Bases de Datos
--  Ximena Ruvalcaba | Bases de Datos
--  Ximena Ruvalcaba | Programación en Python
-- (7 rows)

-- CA3. Resumen con GROUP BY y COUNT / AVG: ¿cuántos inscritos hay por curso?
SELECT cursos.nombre AS curso, COUNT(inscripciones.id) AS inscritos
FROM cursos
LEFT JOIN inscripciones ON cursos.id = inscripciones.curso_id
GROUP BY cursos.id, cursos.nombre
ORDER BY inscritos DESC, cursos.nombre;
--          curso          | inscritos
-- ------------------------+-----------
--  Programación en Python |         3
--  Bases de Datos         |         2
--  Inglés Técnico         |         2
-- (3 rows)
--      Y: ¿cuál es el promedio de edad de los alumnos de cada curso?
SELECT cursos.nombre AS curso, ROUND(AVG(alumnos.edad), 1) AS edad_promedio
FROM cursos
INNER JOIN inscripciones ON cursos.id = inscripciones.curso_id
INNER JOIN alumnos ON inscripciones.alumno_id = alumnos.id
GROUP BY cursos.id, cursos.nombre
ORDER BY edad_promedio DESC;
--          curso          | edad_promedio
-- ------------------------+---------------
--  Bases de Datos         |          26.5
--  Inglés Técnico         |          24.5
--  Programación en Python |          20.3
-- (3 rows)

-- CA3b. ¿Cuántas tareas tiene cada alumno?
-- LEFT JOIN: la pregunta es sobre cada alumno, y Fernanda no tiene tareas. Con INNER
-- JOIN desaparecería del reporte como si no existiera; con LEFT JOIN aparece con 0.
-- Se cuenta tareas.id (no *) para que la fila vacía de Fernanda cuente 0 y no 1.
SELECT alumnos.nombre, COUNT(tareas.id) AS tareas
FROM alumnos
LEFT JOIN tareas ON alumnos.id = tareas.alumno_id
GROUP BY alumnos.id, alumnos.nombre
ORDER BY tareas DESC, alumnos.nombre;
--       nombre      | tareas
-- ------------------+--------
--  Ximena Ruvalcaba |      3
--  Karla Pedroza    |      2
--  Regina Alvarado  |      2
--  Bruno Salas      |      1
--  Emiliano Rangel  |      1
--  Fernanda Ocampo  |      0
-- (6 rows)

-- CA4. Escritura documentada: Bruno ya repasó el simulacro de certificación (tarea 8).
-- Filas que espero tocar: 1
-- Control (misma condición que el cambio):
SELECT tareas.id, tareas.descripcion, tareas.completada FROM tareas WHERE tareas.id = 8;
--  id |              descripcion              | completada
-- ----+---------------------------------------+------------
--   8 | Repasar el simulacro de certificación | f
-- (1 row)
-- El cambio:
UPDATE tareas SET completada = true WHERE id = 8;
-- Filas que tocó (lo que contestó la base):
-- UPDATE 1
-- Comprobación:
SELECT tareas.id, tareas.descripcion, tareas.completada FROM tareas WHERE tareas.id = 8;
--  id |              descripcion              | completada
-- ----+---------------------------------------+------------
--   8 | Repasar el simulacro de certificación | t
-- (1 row)
