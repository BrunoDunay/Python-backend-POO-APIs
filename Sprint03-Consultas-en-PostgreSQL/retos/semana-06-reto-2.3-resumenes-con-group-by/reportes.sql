-- reportes.sql — Sistema de Gestión de Inadaptados (Reto 2.3)
--
-- ESQUEMA (esquema.sql):
--   alumnos(id, nombre, edad, email, fecha_inscripcion)
--   cursos(id, nombre, cupo_maximo)
--   inscripciones(id, alumno_id -> alumnos.id, curso_id -> cursos.id, fecha_inscripcion)
--   tareas(id, descripcion, completada, alumno_id -> alumnos.id, fecha_limite)
-- ESTADO DE LOS DATOS (después del Reto 1.4): 6 alumnos y 9 tareas.
--   Edades: Ximena 19, Karla 22, Regina 34, Bruno 20, Fernanda 27, Emiliano 21.
--   Inscripciones (alumno, curso): (1,1) (1,2) (2,1) (2,3) (3,2) (4,1) (5,3).

-- 1. ¿Qué tareas pendientes tiene cada alumno, y para cuándo?
-- (mi consulta del Reto 2.1)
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

-- 2. ¿Qué alumnos están inscritos en qué cursos?
-- (mi consulta del Reto 2.2)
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

-- 3. ¿Cuántas tareas completó cada alumno?
SELECT alumnos.nombre, COUNT(tareas.id) AS completadas
FROM alumnos
INNER JOIN tareas ON alumnos.id = tareas.alumno_id
WHERE tareas.completada = true
GROUP BY alumnos.id, alumnos.nombre
ORDER BY completadas DESC, alumnos.nombre;
--       nombre      | completadas
-- ------------------+-------------
--  Karla Pedroza    |           2
--  Ximena Ruvalcaba |           2
--  Regina Alvarado  |           1
-- (3 rows)

-- 4. ¿Cuál es el promedio de edad de los alumnos de cada curso?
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

-- Comprobación a mano:
-- a) Las 2 completadas de Karla son las tareas 4 (Entregar el diagrama de clases del
--    gestor) y 5 (Presentar el avance parcial de reportes).
-- b) El 26.5 de Bases de Datos sale de (19 + 34) / 2: Ximena (19) y Regina (34) son
--    las dos inscritas en el curso 2.
