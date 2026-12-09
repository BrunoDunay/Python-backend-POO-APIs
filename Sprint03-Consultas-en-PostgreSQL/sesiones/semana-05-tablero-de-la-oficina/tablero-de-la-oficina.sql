-- ESQUEMA (esquema.sql):
--   alumnos(id, nombre, edad, email, fecha_inscripcion)
--   cursos(id, nombre, cupo_maximo)
--   inscripciones(id, alumno_id -> alumnos.id, curso_id -> cursos.id, fecha_inscripcion)
--   tareas(id, descripcion, completada, alumno_id -> alumnos.id, fecha_limite)
-- DATOS DE PARTIDA: 5 alumnos, 3 cursos, 7 inscripciones y 9 tareas.
--   Bruno Salas es el alumno con id 4; su correo actual es bruno.salas@inadaptados.mx.

-- tablero-de-la-oficina.sql — peticiones del día

-- 1. Alumnos inscritos antes del 1 de febrero, del más antiguo al más reciente (2 filas).
SELECT nombre, fecha_inscripcion
FROM alumnos
WHERE fecha_inscripcion < '2026-02-01'
ORDER BY fecha_inscripcion;
--       nombre      | fecha_inscripcion
-- ------------------+-------------------
--  Ximena Ruvalcaba | 2026-01-12
--  Karla Pedroza    | 2026-01-26
-- (2 rows)

-- 2. Tareas completadas con el alumno_id, por fecha límite y desempate por alumno_id (4 filas).
SELECT descripcion, alumno_id, fecha_limite
FROM tareas
WHERE completada = true
ORDER BY fecha_limite, alumno_id;
--                 descripcion                | alumno_id | fecha_limite
-- -------------------------------------------+-----------+--------------
--  Instalar PostgreSQL en la computadora     |         3 | 2026-02-16
--  Entregar el diagrama de clases del gestor |         1 | 2026-02-20
--  Entregar el diagrama de clases del gestor |         2 | 2026-02-20
--  Presentar el avance parcial de reportes   |         2 | 2026-03-06
-- (4 rows)

-- 3. El alumno de mayor edad, con el encabezado alumno (1 fila).
SELECT nombre AS alumno, edad
FROM alumnos
ORDER BY edad DESC
LIMIT 1;
--      alumno      | edad
-- -----------------+------
--  Regina Alvarado |   34
-- (1 row)

-- 4. Inscripciones registradas en enero, ordenadas por fecha (4 filas).
SELECT id, alumno_id, curso_id, fecha_inscripcion
FROM inscripciones
WHERE fecha_inscripcion >= '2026-01-01' AND fecha_inscripcion < '2026-02-01'
ORDER BY fecha_inscripcion, id;
--  id | alumno_id | curso_id | fecha_inscripcion
-- ----+-----------+----------+-------------------
--   1 |         1 |        1 | 2026-01-12
--   2 |         1 |        2 | 2026-01-12
--   3 |         2 |        1 | 2026-01-26
--   4 |         2 |        3 | 2026-01-28
-- (4 rows)

-- 5. Escritura documentada: corregir el correo de Bruno Salas sobre una copia desechable.
-- 5a. Crear la copia alumnos_practica.
CREATE TABLE alumnos_practica AS
SELECT id, nombre, edad, email, fecha_inscripcion FROM alumnos;
-- SELECT 5
-- 5b. Control: la fila del id 4 (debe dar 1 fila).
SELECT id, nombre, email FROM alumnos_practica WHERE id = 4;
--  id |   nombre    |           email
-- ----+-------------+----------------------------
--   4 | Bruno Salas | bruno.salas@inadaptados.mx
-- (1 row)
-- 5c. El UPDATE con la misma condición (esperado: UPDATE 1).
UPDATE alumnos_practica SET email = 'bruno.salas.r@inadaptados.mx' WHERE id = 4;
-- UPDATE 1
-- 5d. Comprobación: el mismo SELECT del control.
SELECT id, nombre, email FROM alumnos_practica WHERE id = 4;
--  id |   nombre    |            email
-- ----+-------------+------------------------------
--   4 | Bruno Salas | bruno.salas.r@inadaptados.mx
-- (1 row)
-- 5e. Levantar la mesa: borrar la copia.
DROP TABLE alumnos_practica;
-- DROP TABLE
