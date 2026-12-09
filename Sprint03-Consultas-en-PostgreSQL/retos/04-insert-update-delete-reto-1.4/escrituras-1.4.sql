-- Reto 1.4 · Emiliano llegó tarde y hay que meterlo a la base sin romper nada
--
-- ESQUEMA (esquema.sql):
--   alumnos(id SERIAL, nombre, edad, email UNIQUE, fecha_inscripcion)
--   cursos(id, nombre, cupo_maximo)
--   inscripciones(id, alumno_id -> alumnos.id, curso_id -> cursos.id, fecha_inscripcion)
--   tareas(id SERIAL, descripcion, completada DEFAULT false, alumno_id -> alumnos.id, fecha_limite)
-- DATOS DE PARTIDA: 5 alumnos (ids 1 a 5) y 9 tareas (ids 1 a 9).
--
-- escrituras-1.4.sql — en este orden y en ningún otro.
-- Hábito: SELECT de control -> cambio (misma condición) -> SELECT de comprobación.

-- Estado inicial: 5 alumnos y 9 tareas.
SELECT COUNT(*) FROM alumnos;
--  count
-- -------
--      5
-- (1 row)
SELECT COUNT(*) FROM tareas;
--  count
-- -------
--      9
-- (1 row)

-- OPERACIÓN 1a. Control: ¿ya existe Emiliano? (debe dar 0 filas)
SELECT id, nombre, edad, email, fecha_inscripcion FROM alumnos WHERE email = 'emiliano.rangel@inadaptados.mx';
--  id | nombre | edad | email | fecha_inscripcion
-- ----+--------+------+-------+-------------------
-- (0 rows)
-- OPERACIÓN 1b. El INSERT de Emiliano Rangel (sin escribir el id: lo pone SERIAL).
INSERT INTO alumnos (nombre, edad, email, fecha_inscripcion)
VALUES ('Emiliano Rangel', 21, 'emiliano.rangel@inadaptados.mx', '2026-03-16');
-- INSERT 0 1
-- OPERACIÓN 1c. Comprobación: el mismo SELECT del control (id esperado: 6).
SELECT id, nombre, edad, email, fecha_inscripcion FROM alumnos WHERE email = 'emiliano.rangel@inadaptados.mx';
--  id |     nombre      | edad |             email              | fecha_inscripcion
-- ----+-----------------+------+--------------------------------+-------------------
--   6 | Emiliano Rangel |   21 | emiliano.rangel@inadaptados.mx | 2026-03-16
-- (1 row)

-- OPERACIÓN 1d. La primera tarea de Emiliano, pendiente, para el 2026-03-23.
SELECT id, descripcion, completada, alumno_id, fecha_limite FROM tareas WHERE alumno_id = 6;
--  id | descripcion | completada | alumno_id | fecha_limite
-- ----+-------------+------------+-----------+--------------
-- (0 rows)
INSERT INTO tareas (descripcion, completada, alumno_id, fecha_limite)
VALUES ('Correr esquema.sql en su computadora', false, 6, '2026-03-23');
-- INSERT 0 1
SELECT id, descripcion, completada, alumno_id, fecha_limite FROM tareas WHERE alumno_id = 6;
--  id |             descripcion              | completada | alumno_id | fecha_limite
-- ----+--------------------------------------+------------+-----------+--------------
--  10 | Correr esquema.sql en su computadora | f          |         6 | 2026-03-23
-- (1 row)

-- OPERACIÓN 2a. Control: la tarea con id 2 (debe dar 1 fila).
SELECT id, descripcion, completada FROM tareas WHERE id = 2;
--  id |             descripcion             | completada
-- ----+-------------------------------------+------------
--   2 | Subir el esquema.sql al repositorio | f
-- (1 row)
-- OPERACIÓN 2b. UPDATE: marcarla como completada, con la misma condición.
UPDATE tareas SET completada = true WHERE id = 2;
-- UPDATE 1
-- OPERACIÓN 2c. Comprobación: el mismo SELECT del control (completada en t).
SELECT id, descripcion, completada FROM tareas WHERE id = 2;
--  id |             descripcion             | completada
-- ----+-------------------------------------+------------
--   2 | Subir el esquema.sql al repositorio | t
-- (1 row)

-- OPERACIÓN 3a. Control: la tarea con id 9 (debe dar 1 fila).
SELECT id, descripcion, alumno_id FROM tareas WHERE id = 9;
--  id |             descripcion              | alumno_id
-- ----+--------------------------------------+-----------
--   9 | Entregar el reporte de inscripciones |         4
-- (1 row)
-- OPERACIÓN 3b. DELETE de esa tarea, con la misma condición.
DELETE FROM tareas WHERE id = 9;
-- DELETE 1
-- OPERACIÓN 3c. Comprobación: el mismo SELECT (debe dar 0 filas).
SELECT id, descripcion, alumno_id FROM tareas WHERE id = 9;
--  id | descripcion | alumno_id
-- ----+-------------+-----------
-- (0 rows)

-- CIERRE. Conteos finales (esperado: 6 alumnos y 9 tareas).
SELECT COUNT(*) FROM alumnos;
--  count
-- -------
--      6
-- (1 row)
SELECT COUNT(*) FROM tareas;
--  count
-- -------
--      9
-- (1 row)
-- Nueve otra vez, pero no las mismas nueve: falta la 9 y sobra la 10.
-- No volver a cargar esquema.sql: los retos de la Semana 6 parten de estos datos.
