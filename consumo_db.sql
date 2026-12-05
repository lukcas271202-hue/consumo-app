CREATE DATABASE IF NOT EXISTS consumo_db;
USE consumo_db;

CREATE TABLE tarifas (
  servicio     VARCHAR(10) PRIMARY KEY,      -- energia | agua
  unidad       VARCHAR(5)  NOT NULL,         -- kWh | m3
  valor_unidad DECIMAL(10,2) NOT NULL,
  cargo_fijo   DECIMAL(10,2) NOT NULL DEFAULT 0
);

CREATE TABLE consumos (
  id               INT AUTO_INCREMENT PRIMARY KEY,
  servicio         VARCHAR(10) NOT NULL,
  periodo          CHAR(7) NOT NULL,         -- AAAA-MM
  lectura_anterior DECIMAL(10,2) NOT NULL,
  lectura_actual   DECIMAL(10,2) NOT NULL,
  consumo          DECIMAL(10,2) NOT NULL,
  total            DECIMAL(12,2) NOT NULL,
  creado_en        TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (servicio) REFERENCES tarifas(servicio)
);

INSERT INTO tarifas VALUES
  ('energia', 'kWh', 850, 5000),
  ('agua',    'm3', 3200, 12000);
