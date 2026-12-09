-- vivero.sql — Vivero El Sabino: una sola tabla con 12 plantas.
DROP TABLE IF EXISTS plantas;
CREATE TABLE plantas (
    id SERIAL PRIMARY KEY, nombre VARCHAR(100) NOT NULL, precio INTEGER,
    altura_cm INTEGER, existencias INTEGER, fecha_llegada DATE
);
INSERT INTO plantas (nombre, precio, altura_cm, existencias, fecha_llegada) VALUES
    ('Lengua de suegra',   180,  60,  14, '2026-01-08'),
    ('Palma areca',        450, 140,   3, '2026-01-20'),
    ('Nochebuena',          95,  35,  40, '2026-02-02'),
    ('Cactus san pedro',   320,  75,   2, '2026-02-11'),
    ('Helecho de bota',    150,  50,  18, '2026-02-14'),
    ('Bugambilia morada',  260, 110,   7, '2026-02-28'),
    ('Romero en maceta',    60,  25,  55, '2026-03-01'),
    ('Limonero enano',     540, 120,   4, '2026-03-05'),
    ('Suculenta bola',      45,  10,  90, '2026-03-09'),
    ('Ficus lira',         620, 160,   1, '2026-03-12'),
    ('Menta en maceta',     55,  20,  33, '2026-03-15'),
    ('Aloe vera',          110,  40,  22, '2026-03-18');
