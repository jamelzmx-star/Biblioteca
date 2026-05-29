-- ============================================================
--  OPCIÓN A: BIBLIOTECA
--  Ejecutar en phpMyAdmin o en la terminal de XAMPP:
--    mysql -u root -p < sql/biblioteca.sql
-- ============================================================

CREATE DATABASE IF NOT EXISTS biblioteca
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE biblioteca;

-- ─── Tabla 1: autores ────────────────────────────────────────
CREATE TABLE IF NOT EXISTS autores (
    id_autor         INT AUTO_INCREMENT PRIMARY KEY,
    nombre           VARCHAR(100) NOT NULL,
    apellido         VARCHAR(100) NOT NULL,
    nacionalidad     VARCHAR(80),
    fecha_nacimiento DATE,
    creado_en        TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ─── Tabla 2: libros ─────────────────────────────────────────
CREATE TABLE IF NOT EXISTS libros (
    id_libro         INT AUTO_INCREMENT PRIMARY KEY,
    titulo           VARCHAR(200) NOT NULL,
    id_autor         INT,
    genero           VARCHAR(80),
    anio_publicacion INT,
    stock            INT          NOT NULL DEFAULT 0,
    precio           DECIMAL(10,2) NOT NULL,
    creado_en        TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_autor) REFERENCES autores(id_autor) ON DELETE SET NULL
);

-- ─── Tabla 3: prestamos ──────────────────────────────────────
CREATE TABLE IF NOT EXISTS prestamos (
    id_prestamo      INT AUTO_INCREMENT PRIMARY KEY,
    id_libro         INT  NOT NULL,
    nombre_usuario   VARCHAR(150) NOT NULL,
    fecha_prestamo   DATE NOT NULL,
    fecha_devolucion DATE,
    devuelto         BOOLEAN DEFAULT FALSE,
    creado_en        TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_libro) REFERENCES libros(id_libro) ON DELETE CASCADE
);

-- ─── Datos de prueba ─────────────────────────────────────────
INSERT INTO autores (nombre, apellido, nacionalidad, fecha_nacimiento) VALUES
('Gabriel', 'García Márquez', 'Colombiana',  '1927-03-06'),
('Isabel',  'Allende',        'Chilena',     '1942-08-02'),
('Mario',   'Vargas Llosa',   'Peruana',     '1936-03-28');

INSERT INTO libros (titulo, id_autor, genero, anio_publicacion, stock, precio) VALUES
('Cien años de soledad',        1, 'Realismo mágico', 1967, 5, 250.00),
('El amor en los tiempos del cólera', 1, 'Novela',    1985, 3, 220.00),
('La casa de los espíritus',    2, 'Realismo mágico', 1982, 4, 210.00),
('La ciudad y los perros',      3, 'Novela',          1962, 2, 195.00);

INSERT INTO prestamos (id_libro, nombre_usuario, fecha_prestamo, fecha_devolucion, devuelto) VALUES
(1, 'Ana Torres',   '2024-01-10', '2024-01-24', TRUE),
(2, 'Luis Mendoza', '2024-02-01', '2024-02-15', FALSE),
(3, 'Sara Pérez',   '2024-02-10', NULL,          FALSE);
