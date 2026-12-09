-- TRANSFERENCIA — EL REFUGIO DE PERROS (Refugio Casa Patas)
--
-- ESQUEMA Y DATOS (refugio.sql), cuatro tablas:
--   perros(id SERIAL, nombre, edad_anios, fecha_ingreso)
--   voluntarios(id SERIAL, nombre, telefono)
--   vacunas(id SERIAL, perro_id -> perros.id, nombre_vacuna, fecha_aplicacion)
--   paseos(id SERIAL, perro_id -> perros.id, voluntario_id -> voluntarios.id, fecha)
-- Cargar antes:  psql -U postgres -d transferencias_sprint3 -f refugio.sql
--
-- Restricciones: ninguna consulta usa *; toda columna lleva su tabla adelante;
-- las preguntas 2 y 3 incluyen a quien no tiene ni uno; antes de cada consulta
-- escribo cuántos renglones espero y por qué.

-- refugio-reportes.sql

-- 1. Bitácora de paseos: perro, voluntario y día (con nombres, no números).
-- Renglones que espero: 8, uno por paseo (la tabla paseos tiene 8 filas y cada paseo
-- tiene perro y voluntario, así que el INNER JOIN no tira ninguno).
SELECT perros.nombre AS perro, voluntarios.nombre AS voluntario, paseos.fecha
FROM paseos
INNER JOIN perros ON paseos.perro_id = perros.id
INNER JOIN voluntarios ON paseos.voluntario_id = voluntarios.id
ORDER BY paseos.fecha;
--  perro  |   voluntario   |   fecha
-- --------+----------------+------------
--  Canela | Aurora Beltrán | 2026-03-02
--  Frijol | Aurora Beltrán | 2026-03-03
--  Nube   | Paola Nájera   | 2026-03-04
--  Chamoy | Ismael Curiel  | 2026-03-05
--  Canela | Ismael Curiel  | 2026-03-09
--  Nube   | Aurora Beltrán | 2026-03-11
--  Chamoy | Paola Nájera   | 2026-03-12
--  Canela | Paola Nájera   | 2026-03-16
-- (8 rows)

-- 2. Paseos dados por cada voluntario, incluidos los que no han dado ninguno.
-- Renglones que espero: 4, uno por voluntario; Tadeo con 0 porque no aparece en paseos.
SELECT voluntarios.nombre AS voluntario, COUNT(paseos.id) AS paseos
FROM voluntarios
LEFT JOIN paseos ON voluntarios.id = paseos.voluntario_id
GROUP BY voluntarios.id, voluntarios.nombre
ORDER BY paseos DESC, voluntarios.nombre;
--     voluntario    | paseos
-- ------------------+--------
--  Aurora Beltrán   |      3
--  Paola Nájera     |      3
--  Ismael Curiel    |      2
--  Tadeo Villaseñor |      0
-- (4 rows)

-- 3. Vacunas puestas a cada perro, incluidos los que no tienen ninguna.
-- Renglones que espero: 5, uno por perro; Tostada con 0 porque no aparece en vacunas.
SELECT perros.nombre AS perro, COUNT(vacunas.id) AS vacunas
FROM perros
LEFT JOIN vacunas ON perros.id = vacunas.perro_id
GROUP BY perros.id, perros.nombre
ORDER BY vacunas DESC, perros.nombre;
--   perro  | vacunas
-- ---------+---------
--  Nube    |       3
--  Canela  |       2
--  Chamoy  |       1
--  Frijol  |       1
--  Tostada |       0
-- (5 rows)

-- 4. Edad promedio (un decimal) de los perros que sí han salido a pasear.
-- Renglones que espero: 1, un solo promedio. Han salido Canela (3), Frijol (1), Nube (7)
-- y Chamoy (2): (3 + 1 + 7 + 2) / 4 = 3.25, que redondea a 3.3. Tostada no cuenta.
SELECT ROUND(AVG(perros.edad_anios), 1) AS edad_promedio
FROM perros
WHERE perros.id IN (SELECT paseos.perro_id FROM paseos);
--  edad_promedio
-- ---------------
--            3.3
-- (1 row)
-- La trampa: con un INNER JOIN directo cada perro pesa tantas veces como paseos tiene
-- (Canela 3 veces, Nube y Chamoy 2) y el promedio sale mal:
SELECT ROUND(AVG(perros.edad_anios), 1) AS edad_promedio_inflada
FROM perros
INNER JOIN paseos ON perros.id = paseos.perro_id;
--  edad_promedio_inflada
-- -----------------------
--                    3.5
-- (1 row)

-- 5. Perros que necesitan atención esta semana.
-- Mi definición: perros que no han salido a pasear en los últimos 7 días. Tomo como
-- «hoy» el 2026-03-16 (el último paseo registrado), así que necesitan atención los que
-- no tienen paseo desde el 2026-03-10, incluido el que nunca ha salido.
-- Renglones que espero: 2. Último paseo: Canela 03-16, Nube 03-11 y Chamoy 03-12 (al
-- día); Frijol 03-03 (atrasado) y Tostada nunca (atrasada).
SELECT perros.nombre AS perro, MAX(paseos.fecha) AS ultimo_paseo
FROM perros
LEFT JOIN paseos ON perros.id = paseos.perro_id
GROUP BY perros.id, perros.nombre
HAVING MAX(paseos.fecha) IS NULL OR MAX(paseos.fecha) < '2026-03-10'
ORDER BY ultimo_paseo NULLS FIRST;
--   perro  | ultimo_paseo
-- ---------+--------------
--  Tostada |
--  Frijol  | 2026-03-03
-- (2 rows)

-- Conteos de las versiones con INNER JOIN, para la pregunta 1 de DEFIENDE TU DISEÑO:
SELECT voluntarios.nombre AS voluntario, COUNT(paseos.id) AS paseos
FROM voluntarios
INNER JOIN paseos ON voluntarios.id = paseos.voluntario_id
GROUP BY voluntarios.id, voluntarios.nombre
ORDER BY paseos DESC, voluntarios.nombre;
--    voluntario   | paseos
-- ----------------+--------
--  Aurora Beltrán |      3
--  Paola Nájera   |      3
--  Ismael Curiel  |      2
-- (3 rows)
SELECT perros.nombre AS perro, COUNT(vacunas.id) AS vacunas
FROM perros
INNER JOIN vacunas ON perros.id = vacunas.perro_id
GROUP BY perros.id, perros.nombre
ORDER BY vacunas DESC, perros.nombre;
--  perro  | vacunas
-- --------+---------
--  Nube   |       3
--  Canela |       2
--  Chamoy |       1
--  Frijol |       1
-- (4 rows)

-- DEFIENDE TU DISEÑO
-- 1. Preguntas 2 y 3: partí de la tabla de quien tiene que aparecer siempre
--    (voluntarios en la 2, perros en la 3) y pegué la otra con LEFT JOIN, porque el LEFT
--    JOIN conserva todo lo de la tabla del FROM aunque no tenga pareja. Contando
--    paseos.id y vacunas.id, el que no tiene pareja cuenta 0. Conteos: pregunta 2, 4
--    renglones con LEFT y 3 con INNER (se cae Tadeo); pregunta 3, 5 renglones con LEFT
--    y 4 con INNER (se cae Tostada).
-- 2. Pregunta 4: con WHERE perros.id IN (SELECT paseos.perro_id FROM paseos). Así cada
--    perro que ha salido cuenta una sola vez y el que no ha salido queda fuera. Aquí sí
--    es correcto dejarlo fuera, porque la pregunta es justo sobre los que salieron. El
--    INNER JOIN también los deja fuera, pero repite a cada perro una vez por paseo y
--    da 3.5 en lugar de 3.3.
-- 3. Pregunta 5: «necesita atención» = lleva más de una semana sin salir a pasear;
--    crucé perros con paseos (LEFT JOIN, para no perder a Tostada) y filtré el último
--    paseo con HAVING. Descarté «le falta la vacuna de la rabia»: hoy solo saldría
--    Tostada, recién llegada, y es algo que se revisa al ingreso, no cada semana.
