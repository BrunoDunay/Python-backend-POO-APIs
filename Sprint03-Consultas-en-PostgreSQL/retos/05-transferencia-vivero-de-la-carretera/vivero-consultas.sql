-- TRANSFERENCIA — EL VIVERO DE LA CARRETERA (Vivero El Sabino)
--
-- ESQUEMA Y DATOS (vivero.sql), una sola tabla con 12 plantas:
--   plantas(id SERIAL, nombre, precio, altura_cm, existencias, fecha_llegada)
-- Cargar antes:  psql -U postgres -d transferencias_sprint3 -f vivero.sql
--
-- Restricciones: ninguna consulta usa *; los números de las peticiones 2 y 3
-- los eliges tú y los explicas en un comentario; la 4 y la 5 siguen siendo
-- correctas si mañana llegan veinte plantas nuevas.

-- vivero-consultas.sql

-- 1. Hoja del mostrador: lo que vendemos y a cuánto, con encabezados para el cliente.
SELECT nombre AS "Planta", precio AS "Precio (pesos)"
FROM plantas
ORDER BY nombre;
--       Planta       | Precio (pesos)
-- -------------------+----------------
--  Aloe vera         |            110
--  Bugambilia morada |            260
--  Cactus san pedro  |            320
--  Ficus lira        |            620
--  Helecho de bota   |            150
--  Lengua de suegra  |            180
--  Limonero enano    |            540
--  Menta en maceta   |             55
--  Nochebuena        |             95
--  Palma areca       |            450
--  Romero en maceta  |             60
--  Suculenta bola    |             45
-- (12 rows)

-- 2. Las plantas que se están acabando.
-- Elegí 5: «se está acabando» = quedan 5 piezas o menos. Con 5 o menos ya no alcanza
-- para una semana normal de ventas, y en los datos hay un hueco natural: después de
-- la que tiene 4 sigue la Bugambilia con 7, que todavía aguanta.
SELECT nombre, existencias
FROM plantas
WHERE existencias <= 5
ORDER BY existencias, nombre;
--       nombre      | existencias
-- ------------------+-------------
--  Ficus lira       |           1
--  Cactus san pedro |           2
--  Palma areca      |           3
--  Limonero enano   |           4
-- (4 rows)

-- 3. Plantas caras Y altas, para el frente de la entrada.
-- Elegí precio de 300 pesos o más (las que más dejan) y 100 cm o más de altura
-- (las que se ven desde la carretera). Las dos cosas a la vez: AND.
SELECT nombre, precio, altura_cm
FROM plantas
WHERE precio >= 300 AND altura_cm >= 100
ORDER BY precio DESC;
--      nombre     | precio | altura_cm
-- ----------------+--------+-----------
--  Ficus lira     |    620 |       160
--  Limonero enano |    540 |       120
--  Palma areca    |    450 |       140
-- (3 rows)

-- 4. Las tres más baratas, para la promoción del domingo.
-- Sin números escritos: se ordena por precio y se toman tres. El nombre desempata.
SELECT nombre, precio
FROM plantas
ORDER BY precio, nombre
LIMIT 3;
--       nombre      | precio
-- ------------------+--------
--  Suculenta bola   |     45
--  Menta en maceta  |     55
--  Romero en maceta |     60
-- (3 rows)

-- 5. La planta que llegó al último.
-- Si dos llegan el mismo día, gana la que se capturó después (id más alto).
SELECT nombre, fecha_llegada
FROM plantas
ORDER BY fecha_llegada DESC, id DESC
LIMIT 1;
--   nombre   | fecha_llegada
-- -----------+---------------
--  Aloe vera | 2026-03-18
-- (1 row)

-- Comprobación de la pregunta 2 de DEFIENDE TU DISEÑO: la petición 3 con OR.
SELECT nombre, precio, altura_cm
FROM plantas
WHERE precio >= 300 OR altura_cm >= 100
ORDER BY precio DESC;
--       nombre       | precio | altura_cm
-- -------------------+--------+-----------
--  Ficus lira        |    620 |       160
--  Limonero enano    |    540 |       120
--  Palma areca       |    450 |       140
--  Cactus san pedro  |    320 |        75
--  Bugambilia morada |    260 |       110
-- (5 rows)

-- DEFIENDE TU DISEÑO
-- 1. Petición 2: a partir de 5. Con 5 o menos piezas una planta se acaba en una semana
--    de ventas normal, y 5 parte limpio los datos: las cuatro de abajo (1 a 4 piezas)
--    son las urgentes y la siguiente (Bugambilia, 7) todavía tiene margen. Con 10 se
--    habría colado la Bugambilia, que no corre prisa.
-- 2. Petición 3: AND, porque el frente necesita plantas que sean caras y además se vean.
--    Con OR entran dos que no sirven ahí: el Cactus san pedro (caro, pero de 75 cm, no
--    se ve) y la Bugambilia morada (alta, pero de 260 pesos). Con OR salen 5 en lugar de 3.
-- 3. Petición 4: ORDER BY + LIMIT. Un WHERE precio < 61 da hoy las mismas tres, pero si
--    mañana bajan de precio otras plantas salen cuatro o cinco, y si suben las baratas no
--    sale ninguna. ORDER BY + LIMIT siempre da exactamente las tres más baratas.
