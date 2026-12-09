-- papeleria.sql — Papelería La Central: una sola tabla con 10 artículos.
DROP TABLE IF EXISTS articulos;
CREATE TABLE articulos (
    id SERIAL PRIMARY KEY, nombre VARCHAR(100) NOT NULL,
    existencias INTEGER, precio INTEGER, fecha_ultimo_conteo DATE
);
INSERT INTO articulos (nombre, existencias, precio, fecha_ultimo_conteo) VALUES
    ('Cuaderno profesional raya',  48,  38, '2026-03-01'),
    ('Cuaderno profesional cuadro', 52, 38, '2026-03-01'),
    ('Lápiz del número 2',        210,   5, '2026-03-01'),
    ('Goma de migajón',            95,   7, '2026-03-01'),
    ('Sacapuntas de metal',        40,  12, '2026-03-02'),
    ('Juego de geometría',         18,  65, '2026-03-02'),
    ('Cartulina blanca',          120,   9, '2026-03-02'),
    ('Marcador para pizarrón',     34,  22, '2026-03-03'),
    ('Cinta adhesiva chica',       61,  15, '2026-03-03'),
    ('Corrector de cinta',          0,  28, '2026-03-03');
