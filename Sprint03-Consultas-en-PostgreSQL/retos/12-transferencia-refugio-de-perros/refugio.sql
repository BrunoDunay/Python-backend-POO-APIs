-- refugio.sql — Refugio Casa Patas: cuatro tablas.
DROP TABLE IF EXISTS paseos; DROP TABLE IF EXISTS vacunas;
DROP TABLE IF EXISTS voluntarios; DROP TABLE IF EXISTS perros;
CREATE TABLE perros (id SERIAL PRIMARY KEY, nombre VARCHAR(60) NOT NULL, edad_anios INTEGER, fecha_ingreso DATE);
CREATE TABLE voluntarios (id SERIAL PRIMARY KEY, nombre VARCHAR(80) NOT NULL, telefono VARCHAR(20));
CREATE TABLE vacunas (id SERIAL PRIMARY KEY, perro_id INTEGER REFERENCES perros(id),
                      nombre_vacuna VARCHAR(60) NOT NULL, fecha_aplicacion DATE);
CREATE TABLE paseos (id SERIAL PRIMARY KEY, perro_id INTEGER REFERENCES perros(id),
                     voluntario_id INTEGER REFERENCES voluntarios(id), fecha DATE);
INSERT INTO perros (nombre, edad_anios, fecha_ingreso) VALUES
    ('Canela', 3, '2026-01-09'), ('Frijol', 1, '2026-01-22'), ('Nube', 7, '2026-02-04'),
    ('Chamoy', 2, '2026-02-19'), ('Tostada', 5, '2026-03-06');
INSERT INTO voluntarios (nombre, telefono) VALUES
    ('Aurora Beltrán', '449 118 2200'), ('Ismael Curiel', '449 118 3311'),
    ('Paola Nájera', '449 118 4422'), ('Tadeo Villaseñor', '449 118 5533');
INSERT INTO vacunas (perro_id, nombre_vacuna, fecha_aplicacion) VALUES
    (1, 'Rabia', '2026-01-15'), (1, 'Parvovirus', '2026-02-15'), (2, 'Rabia', '2026-01-28'),
    (3, 'Rabia', '2026-02-10'), (3, 'Moquillo', '2026-02-24'), (3, 'Parvovirus', '2026-03-10'),
    (4, 'Rabia', '2026-02-25');
INSERT INTO paseos (perro_id, voluntario_id, fecha) VALUES
    (1, 1, '2026-03-02'), (1, 2, '2026-03-09'), (2, 1, '2026-03-03'), (3, 3, '2026-03-04'),
    (3, 1, '2026-03-11'), (4, 2, '2026-03-05'), (4, 3, '2026-03-12'), (1, 3, '2026-03-16');
