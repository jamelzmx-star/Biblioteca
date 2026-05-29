-- ============================================================
--  OPCIÓN B: GIMNASIO
--  Ejecutar en phpMyAdmin o en la terminal de XAMPP:
--    mysql -u root -p < sql/gimnasio.sql
--
--  Para usar esta opción:
--    1. Cambia 'database': 'biblioteca' → 'gimnasio' en app/config.py
--    2. Cambia TABLAS = [...] en app/utils/backup.py
--    3. Importa los modelos de app/models/gimnasio/ en routes y menu
-- ============================================================

CREATE DATABASE IF NOT EXISTS gimnasio
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE gimnasio;

-- ─── Tabla 1: entrenadores ───────────────────────────────────
CREATE TABLE IF NOT EXISTS entrenadores (
    id_entrenador INT AUTO_INCREMENT PRIMARY KEY,
    nombre        VARCHAR(100) NOT NULL,
    apellido      VARCHAR(100) NOT NULL,
    especialidad  VARCHAR(100),
    telefono      VARCHAR(20),
    salario       DECIMAL(10,2),
    creado_en     TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ─── Tabla 2: miembros ───────────────────────────────────────
CREATE TABLE IF NOT EXISTS miembros (
    id_miembro     INT AUTO_INCREMENT PRIMARY KEY,
    nombre         VARCHAR(100) NOT NULL,
    apellido       VARCHAR(100) NOT NULL,
    email          VARCHAR(150),
    telefono       VARCHAR(20),
    fecha_registro DATE,
    creado_en      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ─── Tabla 3: membresias ─────────────────────────────────────
CREATE TABLE IF NOT EXISTS membresias (
    id_membresia  INT AUTO_INCREMENT PRIMARY KEY,
    id_miembro    INT NOT NULL,
    id_entrenador INT,
    tipo          ENUM('basica','estandar','premium') DEFAULT 'basica',
    fecha_inicio  DATE NOT NULL,
    fecha_fin     DATE NOT NULL,
    costo         DECIMAL(10,2) NOT NULL,
    activa        BOOLEAN DEFAULT TRUE,
    creado_en     TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_miembro)    REFERENCES miembros(id_miembro)        ON DELETE CASCADE,
    FOREIGN KEY (id_entrenador) REFERENCES entrenadores(id_entrenador) ON DELETE SET NULL
);

-- ─── Datos de prueba ─────────────────────────────────────────
INSERT INTO entrenadores (nombre, apellido, especialidad, telefono, salario) VALUES
('Carlos', 'Ruiz',    'Musculación',   '555-0101', 15000.00),
('Diana',  'Lozano',  'Cardio / HIIT', '555-0202', 13500.00),
('Marco',  'Salinas', 'Yoga / Pilates','555-0303', 12000.00);

INSERT INTO miembros (nombre, apellido, email, telefono, fecha_registro) VALUES
('Pedro',  'Gómez',   'pedro@mail.com',  '555-1111', '2024-01-05'),
('Laura',  'Herrera', 'laura@mail.com',  '555-2222', '2024-01-20'),
('Tomás',  'Ríos',    'tomas@mail.com',  '555-3333', '2024-02-01');

INSERT INTO membresias (id_miembro, id_entrenador, tipo, fecha_inicio, fecha_fin, costo, activa) VALUES
(1, 1, 'premium',  '2024-01-05', '2024-07-05', 1200.00, TRUE),
(2, 2, 'estandar', '2024-01-20', '2024-04-20',  600.00, TRUE),
(3, NULL,'basica', '2024-02-01', '2024-03-01',  250.00, FALSE);
