-- esquema.sql — Sistema de Gestión de Inadaptados (Sprint 3)
-- RECONSTRUIDO a partir de los datos que dan los enunciados del sprint
-- (no se encontró el archivo original). Deja la base en su punto de partida:
--   psql -U postgres -d inadaptados_sprint3 -f esquema.sql
-- Datos: 5 alumnos, 3 cursos, 7 inscripciones y 9 tareas.

DROP TABLE IF EXISTS tareas;
DROP TABLE IF EXISTS inscripciones;
DROP TABLE IF EXISTS cursos;
DROP TABLE IF EXISTS alumnos;

CREATE TABLE alumnos (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    edad INTEGER,
    email VARCHAR(120) UNIQUE NOT NULL,
    fecha_inscripcion DATE
);

CREATE TABLE cursos (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    cupo_maximo INTEGER
);

CREATE TABLE inscripciones (
    id SERIAL PRIMARY KEY,
    alumno_id INTEGER NOT NULL REFERENCES alumnos(id),
    curso_id INTEGER NOT NULL REFERENCES cursos(id),
    fecha_inscripcion DATE
);

CREATE TABLE tareas (
    id SERIAL PRIMARY KEY,
    descripcion VARCHAR(200) NOT NULL,
    completada BOOLEAN DEFAULT false,
    alumno_id INTEGER NOT NULL REFERENCES alumnos(id),
    fecha_limite DATE
);

INSERT INTO alumnos (nombre, edad, email, fecha_inscripcion) VALUES
    ('Ximena Ruvalcaba', 19, 'ximena.ruvalcaba@inadaptados.mx', '2026-01-12'),
    ('Karla Pedroza',    22, 'karla.pedroza@inadaptados.mx',    '2026-01-26'),
    ('Regina Alvarado',  34, 'regina.alvarado@inadaptados.mx',  '2026-02-03'),
    ('Bruno Salas',      20, 'bruno.salas@inadaptados.mx',      '2026-02-09'),
    ('Fernanda Ocampo',  27, 'fernanda.ocampo@inadaptados.mx',  '2026-02-16');

INSERT INTO cursos (nombre, cupo_maximo) VALUES
    ('Programación en Python', 25),
    ('Bases de Datos',         20),
    ('Inglés Técnico',         30);

INSERT INTO inscripciones (alumno_id, curso_id, fecha_inscripcion) VALUES
    (1, 1, '2026-01-12'),
    (1, 2, '2026-01-12'),
    (2, 1, '2026-01-26'),
    (2, 3, '2026-01-28'),
    (3, 2, '2026-02-03'),
    (4, 1, '2026-02-09'),
    (5, 3, '2026-02-16');

INSERT INTO tareas (descripcion, completada, alumno_id, fecha_limite) VALUES
    ('Entregar el diagrama de clases del gestor', true,  1, '2026-02-20'),
    ('Subir el esquema.sql al repositorio',       false, 1, '2026-03-06'),
    ('Documentar las consultas con comentarios',  false, 1, '2026-03-13'),
    ('Entregar el diagrama de clases del gestor', true,  2, '2026-02-20'),
    ('Presentar el avance parcial de reportes',   true,  2, '2026-03-06'),
    ('Instalar PostgreSQL en la computadora',     true,  3, '2026-02-16'),
    ('Repasar los apuntes de la unidad 2',        false, 3, '2026-03-10'),
    ('Repasar el simulacro de certificación',     false, 4, '2026-03-20'),
    ('Entregar el reporte de inscripciones',      false, 4, '2026-03-18');
