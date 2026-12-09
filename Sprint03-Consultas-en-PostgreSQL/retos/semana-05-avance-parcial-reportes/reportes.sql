-- reportes.sql — Sistema de Gestión de Inadaptados (avance parcial)
-- Corre contra la base PostgreSQL local (aquí: inadaptados_sprint3).
-- Para dejar la base en su punto de partida: psql -U postgres -d inadaptados_sprint3 -f esquema.sql
--
-- ESQUEMA (esquema.sql):
--   alumnos(id, nombre, edad, email, fecha_inscripcion)
--   cursos(id, nombre, cupo_maximo)
--   inscripciones(id, alumno_id -> alumnos.id, curso_id -> cursos.id, fecha_inscripcion)
--   tareas(id, descripcion, completada, alumno_id -> alumnos.id, fecha_limite)
-- DATOS: después del Reto 1.4, 6 alumnos y 9 tareas.

-- 1. Lectura filtrada: ¿qué tareas pendientes hay y para cuándo?
SELECT id, descripcion, alumno_id, fecha_limite
FROM tareas
WHERE completada = false
ORDER BY fecha_limite;
--  id |               descripcion                | alumno_id | fecha_limite
-- ----+------------------------------------------+-----------+--------------
--   7 | Repasar los apuntes de la unidad 2       |         3 | 2026-03-10
--   3 | Documentar las consultas con comentarios |         1 | 2026-03-13
--   8 | Repasar el simulacro de certificación    |         4 | 2026-03-20
--  10 | Correr esquema.sql en su computadora     |         6 | 2026-03-23
-- (4 rows)

-- 2. Lectura con condiciones múltiples: alumnos de más de 20 años que se inscribieron
--    antes de marzo (los que ya llevan tiempo en el grupo y no son de primer ingreso).
SELECT nombre, edad, fecha_inscripcion
FROM alumnos
WHERE edad > 20 AND fecha_inscripcion < '2026-03-01'
ORDER BY nombre;
--      nombre      | edad | fecha_inscripcion
-- -----------------+------+-------------------
--  Fernanda Ocampo |   27 | 2026-02-16
--  Karla Pedroza   |   22 | 2026-01-26
--  Regina Alvarado |   34 | 2026-02-03
-- (3 rows)

-- 3. Lectura acotada: ¿cuáles son los tres alumnos de más edad?
SELECT nombre, edad
FROM alumnos
ORDER BY edad DESC, nombre
LIMIT 3;
--      nombre      | edad
-- -----------------+------
--  Regina Alvarado |   34
--  Fernanda Ocampo |   27
--  Karla Pedroza   |   22
-- (3 rows)

-- 4. Escritura documentada: Regina ya repasó los apuntes de la unidad 2 (tarea 7).
-- Filas que espero tocar: 1
-- 4a. Control: el SELECT con la misma condición que llevará el cambio.
SELECT id, descripcion, completada FROM tareas WHERE id = 7;
--  id |            descripcion             | completada
-- ----+------------------------------------+------------
--   7 | Repasar los apuntes de la unidad 2 | f
-- (1 row)
-- 4b. El cambio.
UPDATE tareas SET completada = true WHERE id = 7;
-- UPDATE 1
-- 4c. Comprobación: el resultado después del cambio.
SELECT id, descripcion, completada FROM tareas WHERE id = 7;
--  id |            descripcion             | completada
-- ----+------------------------------------+------------
--   7 | Repasar los apuntes de la unidad 2 | t
-- (1 row)
