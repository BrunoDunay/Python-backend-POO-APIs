-- inscripciones_mal_hechas.sql — la tabla heredada del Reto 2.2 (8 filas).
-- RECONSTRUIDA: el curso no incluyó el archivo; los datos siguen las pistas del reto
-- (personas y cursos repetidos, karla@inadaptados.mx y Ana Cardona escritos varias veces).
DROP TABLE IF EXISTS inscripciones_mal_hechas;
CREATE TABLE inscripciones_mal_hechas (
    id SERIAL PRIMARY KEY,
    alumno_nombre VARCHAR(100),
    alumno_email VARCHAR(120),
    curso_nombre VARCHAR(100),
    curso_profesor VARCHAR(100)
);
INSERT INTO inscripciones_mal_hechas (alumno_nombre, alumno_email, curso_nombre, curso_profesor) VALUES
    ('Ximena Ruvalcaba', 'ximena@inadaptados.mx', 'Python básico',  'Rodrigo Delgado'),
    ('Ximena Ruvalcaba', 'ximena@inadaptados.mx', 'Bases de datos', 'Ana Cardona'),
    ('Karla Pedroza',    'karla@inadaptados.mx',  'Python básico',  'Rodrigo Delgado'),
    ('Karla Pedroza',    'karla@inadaptados.mx',  'Inglés técnico', 'Laura Méndez'),
    ('Bruno Salas',      'bruno@inadaptados.mx',  'Bases de datos', 'Ana Cardona'),
    ('Bruno Salas',      'bruno@inadaptados.mx',  'Python básico',  'Rodrigo Delgado'),
    ('Regina Alvarado',  'regina@inadaptados.mx', 'Bases de datos', 'Ana Cardona'),
    ('Regina Alvarado',  'regina@inadaptados.mx', 'Inglés técnico', 'Laura Méndez');
