-- diagnostico.sql
--
-- ESQUEMA (esquema.sql):
--   alumnos(id, nombre, edad, email, fecha_inscripcion)
--   cursos(id, nombre, cupo_maximo)
--   inscripciones(id, alumno_id -> alumnos.id, curso_id -> cursos.id, fecha_inscripcion)
--   tareas(id, descripcion, completada, alumno_id -> alumnos.id, fecha_limite)
-- ESTADO DE LOS DATOS (después del Reto 1.4): 6 alumnos (Ximena 1, Karla 2, Regina 3,
-- Bruno 4, Fernanda 5, Emiliano 6), 7 inscripciones y 9 tareas (ids 1 a 8 y 10).
-- Tareas por alumno: Ximena 3, Karla 2, Regina 2, Bruno 1, Fernanda 0, Emiliano 1.

-- PASO 1. REPORTE DE CARGA DE TRABAJO — oficina del campus
-- (no corrijas nada todavía: primero observa)
SELECT alumnos.nombre, COUNT(tareas.id) AS tareas_totales
FROM alumnos
INNER JOIN inscripciones ON alumnos.id = inscripciones.alumno_id
INNER JOIN tareas ON alumnos.id = tareas.alumno_id
GROUP BY alumnos.nombre
ORDER BY tareas_totales DESC, alumnos.nombre;
--       nombre      | tareas_totales
-- ------------------+----------------
--  Ximena Ruvalcaba |              6
--  Karla Pedroza    |              4
--  Regina Alvarado  |              2
--  Bruno Salas      |              1
-- (4 rows)

-- PASO 2. Alumno por alumno, lo que dice el reporte y lo que dice la tabla tareas.
--   Ximena Ruvalcaba:  reporte 6 | tareas 3   (sobra el doble)
--   Karla Pedroza:     reporte 4 | tareas 2   (sobra el doble)
--   Regina Alvarado:   reporte 2 | tareas 2   (bien)
--   Bruno Salas:       reporte 1 | tareas 1   (bien)
--   Fernanda Ocampo:   no sale   | tareas 0   (falta)
--   Emiliano Rangel:   no sale   | tareas 1   (falta)
--   El reporte suma 13; la tabla tareas tiene 9.

-- PASO 3. HIPÓTESIS (escrita antes de tocar la consulta)
-- Sobran renglones porque la consulta cruza inscripciones aunque la pregunta no es de
-- cursos: cada tarea se repite una vez por cada curso del alumno. Ximena y Karla están
-- en 2 cursos, así que sus tareas cuentan doble (3 x 2 = 6, 2 x 2 = 4); Regina y Bruno
-- están en 1 curso y salen bien. Faltan dos personas porque los dos INNER JOIN exigen
-- pareja: Fernanda no tiene tareas y Emiliano no tiene inscripciones, y el INNER JOIN
-- tira a los dos antes de contar.

-- PASO 4. EXPERIMENTO MÍNIMO: la misma consulta sin el resumen, para ver cada montón.
SELECT alumnos.nombre, inscripciones.curso_id, tareas.id AS tarea_id
FROM alumnos
INNER JOIN inscripciones ON alumnos.id = inscripciones.alumno_id
INNER JOIN tareas ON alumnos.id = tareas.alumno_id
ORDER BY alumnos.nombre, tareas.id, inscripciones.curso_id;
--       nombre      | curso_id | tarea_id
-- ------------------+----------+----------
--  Bruno Salas      |        1 |        8
--  Karla Pedroza    |        1 |        4
--  Karla Pedroza    |        3 |        4
--  Karla Pedroza    |        1 |        5
--  Karla Pedroza    |        3 |        5
--  Regina Alvarado  |        2 |        6
--  Regina Alvarado  |        2 |        7
--  Ximena Ruvalcaba |        1 |        1
--  Ximena Ruvalcaba |        2 |        1
--  Ximena Ruvalcaba |        1 |        2
--  Ximena Ruvalcaba |        2 |        2
--  Ximena Ruvalcaba |        1 |        3
--  Ximena Ruvalcaba |        2 |        3
-- (13 rows)
-- Se confirma: cada tarea de Ximena y de Karla aparece dos veces, una por curso
-- (curso_id 1 y 2, y 1 y 3), y ni Fernanda ni Emiliano aparecen.

-- PASO 5. CONSULTA CORREGIDA (6 renglones, Fernanda con 0, la columna suma 9).
-- Sin inscripciones (la pregunta no es de cursos), LEFT JOIN para no perder a quien no
-- tiene tareas, COUNT(tareas.id) para que el vacío cuente 0, y GROUP BY por id para no
-- juntar a dos alumnos que algún día se llamen igual.
SELECT alumnos.nombre, COUNT(tareas.id) AS tareas_totales
FROM alumnos
LEFT JOIN tareas ON alumnos.id = tareas.alumno_id
GROUP BY alumnos.id, alumnos.nombre
ORDER BY tareas_totales DESC, alumnos.nombre;
--       nombre      | tareas_totales
-- ------------------+----------------
--  Ximena Ruvalcaba |              3
--  Karla Pedroza    |              2
--  Regina Alvarado  |              2
--  Bruno Salas      |              1
--  Emiliano Rangel  |              1
--  Fernanda Ocampo  |              0
-- (6 rows)
-- Comprobación de la suma:
SELECT SUM(conteo.tareas_totales) AS suma
FROM (
    SELECT COUNT(tareas.id) AS tareas_totales
    FROM alumnos
    LEFT JOIN tareas ON alumnos.id = tareas.alumno_id
    GROUP BY alumnos.id
) AS conteo;
--  suma
-- ------
--     9
-- (1 row)
