-- ============================================================
-- AI Configuration Pricing System — MySQL Schema
-- ============================================================
-- Run this script once before starting the Flask backend.
-- Usage: mysql -u root -p < schema.sql
-- ============================================================

CREATE DATABASE IF NOT EXISTS ai_pricing_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE ai_pricing_db;

-- ── customers ──────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS customers (
    customer_id        INT             NOT NULL AUTO_INCREMENT,
    customer_name      VARCHAR(200)    NOT NULL,
    customer_type      ENUM('New','Regular') NOT NULL DEFAULT 'New',
    total_orders       INT             NOT NULL DEFAULT 0,
    discount_percentage FLOAT          NOT NULL DEFAULT 0.0,
    created_at         DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at         DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP
                                                ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (customer_id),
    INDEX idx_customer_type (customer_type),
    INDEX idx_customer_name (customer_name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ── orders ─────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS orders (
    order_id           INT             NOT NULL AUTO_INCREMENT,
    customer_type      ENUM('New','Regular') NOT NULL,
    ram                VARCHAR(20)     NOT NULL,
    processor          VARCHAR(50)     NOT NULL,
    storage            VARCHAR(50)     NOT NULL,
    screen_size        VARCHAR(20)     NOT NULL,
    display_type       VARCHAR(20)     NOT NULL,
    graphics           VARCHAR(50)     NOT NULL,
    battery            VARCHAR(20)     NOT NULL,
    operating_system   VARCHAR(50)     NOT NULL,
    brand              VARCHAR(50)     NOT NULL,
    warranty           VARCHAR(20)     NOT NULL,
    price              DECIMAL(12, 2)  NOT NULL,
    order_date         DATE            NOT NULL DEFAULT (CURRENT_DATE),
    created_at         DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (order_id),
    INDEX idx_brand         (brand),
    INDEX idx_customer_type (customer_type),
    INDEX idx_price         (price),
    INDEX idx_order_date    (order_date)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ── Sample data (customers) ────────────────────────────────
INSERT INTO customers (customer_name, customer_type, total_orders, discount_percentage) VALUES
  ('Acme Corporation',    'Regular', 42, 12.0),
  ('Stellar Tech Pvt Ltd','Regular', 28, 10.0),
  ('Northwind Traders',   'New',      3,  2.0),
  ('Globex Industries',   'Regular', 67, 15.0),
  ('Initech Solutions',   'New',      1,  0.0),
  ('Umbrella Systems',    'Regular', 19,  8.0),
  ('Wayne Enterprises',   'Regular', 88, 18.0),
  ('Pied Piper Inc',      'New',      4,  3.0);

-- ── Sample data (orders) ───────────────────────────────────
INSERT INTO orders
  (customer_type, ram, processor, storage, screen_size, display_type,
   graphics, battery, operating_system, brand, warranty, price, order_date)
VALUES
  ('Regular','16GB','Intel i7','512GB SSD','14 Inch','IPS','NVIDIA RTX 4060','6 Cell','Windows 11','Dell','2 Years',  72000, '2025-11-12'),
  ('New',     '8GB','Intel i5','256GB SSD','15.6 Inch','LCD','Integrated','4 Cell','Windows 11','HP','1 Year',       45000, '2025-11-10'),
  ('Regular','32GB','Intel i9','1TB SSD',  '17 Inch','OLED','NVIDIA RTX 4060','8 Cell','Windows 11','Lenovo','3 Years',125000,'2025-11-08'),
  ('New',    '16GB','Intel i7','512GB SSD','14 Inch','IPS','NVIDIA RTX 3050','6 Cell','Windows 11','Asus','2 Years',  68000, '2025-11-05'),
  ('Regular', '8GB','Intel i3','256GB SSD','14 Inch','LCD','Integrated','4 Cell','Linux','Acer','1 Year',             32000, '2025-11-03'),
  ('Regular','64GB','Intel i9','2TB SSD',  '17 Inch','OLED','NVIDIA RTX 4060','8 Cell','Windows 11','Dell','3 Years',185000,'2025-10-29'),
  ('New',    '16GB','Intel i5','512GB SSD','15.6 Inch','IPS','Integrated','6 Cell','Windows 11','HP','1 Year',        58000, '2025-10-25'),
  ('Regular','32GB','Intel i7','1TB SSD',  '15.6 Inch','IPS','NVIDIA RTX 3050','6 Cell','Windows 11','Lenovo','2 Years',95000,'2025-10-20'),
  ('New',     '8GB','Intel i3','256GB SSD','14 Inch','LCD','Integrated','4 Cell','Ubuntu','Acer','1 Year',            30000, '2025-10-18'),
  ('Regular','16GB','Intel i7','512GB SSD','14 Inch','OLED','NVIDIA RTX 3050','6 Cell','Windows 11','Asus','2 Years', 65000, '2025-10-15');
