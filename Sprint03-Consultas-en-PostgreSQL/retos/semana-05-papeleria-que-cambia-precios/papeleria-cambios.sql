-- TRANSFERENCIA — LA PAPELERÍA QUE CAMBIA PRECIOS EL LUNES (Papelería La Central)
--
-- ESQUEMA Y DATOS (papeleria.sql), una sola tabla con 10 artículos:
--   articulos(id SERIAL, nombre, existencias, precio, fecha_ultimo_conteo)
-- Cargar antes:  psql -U postgres -d transferencias_sprint3 -f papeleria.sql
--
-- Regla: cada cambio va entre su SELECT de control (misma condición) y su
-- SELECT de comprobación, con un comentario de cuántas filas esperas tocar.

-- papeleria-cambios.sql — en el orden en que lo corrí.

-- 1. Plumas de gel negras: 60 piezas a 14 pesos (INSERT, sin escribir el id).
-- Filas que espero tocar: 1 (y el control debe dar 0: si ya existiera no se inserta otra vez).
SELECT id, nombre, existencias, precio FROM articulos WHERE nombre = 'Pluma de gel negra';
--  id | nombre | existencias | precio
-- ----+--------+-------------+--------
-- (0 rows)
INSERT INTO articulos (nombre, existencias, precio, fecha_ultimo_conteo)
VALUES ('Pluma de gel negra', 60, 14, CURRENT_DATE);
-- INSERT 0 1
SELECT id, nombre, existencias, precio FROM articulos WHERE nombre = 'Pluma de gel negra';
--  id |       nombre       | existencias | precio
-- ----+--------------------+-------------+--------
--  11 | Pluma de gel negra |          60 |     14
-- (1 row)

-- 2. El cuaderno de cuadro sube a 42; el de raya no se mueve.
-- Filas que espero tocar: 1
SELECT id, nombre, precio FROM articulos WHERE id = 2;
--  id |           nombre            | precio
-- ----+-----------------------------+--------
--   2 | Cuaderno profesional cuadro |     38
-- (1 row)
UPDATE articulos SET precio = 42 WHERE id = 2;
-- UPDATE 1
SELECT id, nombre, precio FROM articulos WHERE id = 2;
--  id |           nombre            | precio
-- ----+-----------------------------+--------
--   2 | Cuaderno profesional cuadro |     42
-- (1 row)
-- Y el de raya sigue en 38:
SELECT id, nombre, precio FROM articulos WHERE nombre LIKE 'Cuaderno profesional%' ORDER BY id;
--  id |           nombre            | precio
-- ----+-----------------------------+--------
--   1 | Cuaderno profesional raya   |     38
--   2 | Cuaderno profesional cuadro |     42
-- (2 rows)

-- 3. Se vendieron 35 lápices: actualizar existencias y la fecha del conteo a la de hoy.
-- Filas que espero tocar: 1
SELECT id, nombre, existencias, fecha_ultimo_conteo FROM articulos WHERE id = 3;
--  id |       nombre       | existencias | fecha_ultimo_conteo
-- ----+--------------------+-------------+---------------------
--   3 | Lápiz del número 2 |         210 | 2026-03-01
-- (1 row)
UPDATE articulos
SET existencias = existencias - 35, fecha_ultimo_conteo = CURRENT_DATE
WHERE id = 3;
-- UPDATE 1
SELECT id, nombre, existencias, fecha_ultimo_conteo FROM articulos WHERE id = 3;
--  id |       nombre       | existencias | fecha_ultimo_conteo
-- ----+--------------------+-------------+---------------------
--   3 | Lápiz del número 2 |         175 | 2026-12-08
-- (1 row)

-- 4. El corrector de cinta se da de baja.
-- Filas que espero tocar: 1
SELECT id, nombre, existencias FROM articulos WHERE id = 10;
--  id |       nombre       | existencias
-- ----+--------------------+-------------
--  10 | Corrector de cinta |           0
-- (1 row)
DELETE FROM articulos WHERE id = 10;
-- DELETE 1
SELECT id, nombre, existencias FROM articulos WHERE id = 10;
--  id | nombre | existencias
-- ----+--------+-------------
-- (0 rows)

-- 5. Todo lo que cueste menos de 10 pesos sube un peso.
-- Filas que espero tocar: 3 (las contó el SELECT de control: lápiz, goma y cartulina)
SELECT id, nombre, precio FROM articulos WHERE precio < 10 ORDER BY id;
--  id |       nombre       | precio
-- ----+--------------------+--------
--   3 | Lápiz del número 2 |      5
--   4 | Goma de migajón    |      7
--   7 | Cartulina blanca   |      9
-- (3 rows)
UPDATE articulos SET precio = precio + 1 WHERE precio < 10;
-- UPDATE 3
-- Comprobación por id: con la misma condición (precio < 10) la cartulina ya no saldría,
-- porque ahora cuesta 10 pesos.
SELECT id, nombre, precio FROM articulos WHERE id IN (3, 4, 7) ORDER BY id;
--  id |       nombre       | precio
-- ----+--------------------+--------
--   3 | Lápiz del número 2 |      6
--   4 | Goma de migajón    |      8
--   7 | Cartulina blanca   |     10
-- (3 rows)

-- DEFIENDE TU DISEÑO
-- 1. Punto 2: usé WHERE id = 2, la llave de la fila, que no se puede repetir. Descarté
--    WHERE nombre LIKE 'Cuaderno profesional%': el control habría contestado 2 filas
--    (raya y cuadro) y el UPDATE habría subido también el de raya a 42.
-- 2. Punto 3: la resta la hizo la base (existencias = existencias - 35). Si yo hubiera
--    calculado 210 - 35 y escrito existencias = 175, y otra persona captura al mismo
--    tiempo una venta de 10 sobre el mismo 210, los dos escriben un número fijo y la
--    última escritura borra la otra venta. Con la resta en la base, cada UPDATE parte
--    del valor que hay en ese momento y las dos ventas se descuentan.
-- 3. Punto 5: lo supe con el SELECT de control con la misma condición: contestó 3 filas
--    y el UPDATE contestó UPDATE 3. Sin WHERE habría subido un peso a los 10 artículos
--    (UPDATE 10), incluidos cuadernos, juego de geometría y plumas, y no hay vuelta atrás.
