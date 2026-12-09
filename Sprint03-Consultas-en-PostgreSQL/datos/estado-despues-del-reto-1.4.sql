-- estado-despues-del-reto-1.4.sql — las escrituras del Reto 1.4, sin los SELECT.
-- Para volver al estado del que parten los retos de la Semana 6 (6 alumnos y 9 tareas):
--   psql -U postgres -d inadaptados_sprint3 -f esquema.sql
--   psql -U postgres -d inadaptados_sprint3 -f estado-despues-del-reto-1.4.sql
INSERT INTO alumnos (nombre, edad, email, fecha_inscripcion)
VALUES ('Emiliano Rangel', 21, 'emiliano.rangel@inadaptados.mx', '2026-03-16');
INSERT INTO tareas (descripcion, completada, alumno_id, fecha_limite)
VALUES ('Correr esquema.sql en su computadora', false, 6, '2026-03-23');
UPDATE tareas SET completada = true WHERE id = 2;
DELETE FROM tareas WHERE id = 9;
