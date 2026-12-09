-- reportes.sql — Sistema de Gestión de Inadaptados (Reto 2.1)
-- Preguntas de negocio resueltas con SQL contra la base PostgreSQL local.
--
-- ESQUEMA (esquema.sql):
--   alumnos(id, nombre, edad, email, fecha_inscripcion)
--   cursos(id, nombre, cupo_maximo)
--   inscripciones(id, alumno_id -> alumnos.id, curso_id -> cursos.id, fecha_inscripcion)
--   tareas(id, descripcion, completada, alumno_id -> alumnos.id, fecha_limite)
-- ESTADO DE LOS DATOS (después del Reto 1.4): 6 alumnos (Ximena 1, Karla 2, Regina 3,
-- Bruno 4, Fernanda 5, Emiliano 6) y 9 tareas (ids 1 a 8 y 10; la 2 ya está completada,
-- la 9 ya no existe). Valores de tareas.alumno_id: 1, 1, 1, 2, 2, 3, 3, 4, 6.

-- 1. ¿Qué tareas pendientes tiene cada alumno, y para cuándo?
SELECT alumnos.nombre, tareas.descripcion, tareas.fecha_limite
FROM alumnos
INNER JOIN tareas ON alumnos.id = tareas.alumno_id
WHERE tareas.completada = false
ORDER BY tareas.fecha_limite;

-- Salida de la base:
--       nombre      |               descripcion                | fecha_limite
-- ------------------+------------------------------------------+--------------
--  Regina Alvarado  | Repasar los apuntes de la unidad 2       | 2026-03-10
--  Ximena Ruvalcaba | Documentar las consultas con comentarios | 2026-03-13
--  Bruno Salas      | Repasar el simulacro de certificación    | 2026-03-20
--  Emiliano Rangel  | Correr esquema.sql en su computadora     | 2026-03-23
-- (4 rows)
-- Pregunta de comprobación: Fernanda Ocampo no aparece en esta lista. ¿Por qué?
-- Porque Fernanda (id 5) no tiene ninguna tarea: el 5 no aparece en tareas.alumno_id.
-- El INNER JOIN solo deja los renglones de alumnos que encuentran pareja en tareas,
-- así que ella se cae antes de que el WHERE filtre las pendientes.
