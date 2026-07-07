CREATE DATABASE IF NOT EXISTS ecommerce_db;

USE ecommerce_db;

CREATE TABLE IF NOT EXISTS discounts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    code VARCHAR(50) NOT NULL UNIQUE,
    description VARCHAR(255),
    discount_percent FLOAT NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT FALSE,
    is_deleted BOOLEAN NOT NULL DEFAULT FALSE,
    deleted_at DATETIME NULL
);

DELETE FROM discounts WHERE id IN (1, 2, 3);

INSERT INTO discounts (id, code, description, discount_percent, is_active, is_deleted, deleted_at) VALUES
(1, 'SALE10', 'Giam 10% cho don hang tren 200k', 10.0, FALSE, FALSE, NULL),
(2, 'SUMMER2026', 'Chuong trinh khuyen mai he 2026 - dang chay', 20.0, TRUE, FALSE, NULL),
(3, 'TESTCODE', 'Ma test tao nham, can xoa', 5.0, FALSE, FALSE, NULL);

SELECT * FROM discounts;
