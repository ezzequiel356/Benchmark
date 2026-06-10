CREATE DATABASE IF NOT EXISTS benchmark;
USE benchmark;

CREATE TABLE IF NOT EXISTS benchmark_records (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    test_id VARCHAR(100) NOT NULL,
    request_id VARCHAR(100) NOT NULL,
    value INTEGER NOT NULL,
    description TEXT,
    sent_at DATETIME,
    service_instance VARCHAR(100) NOT NULL,
    db_created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_benchmark_request UNIQUE (test_id, request_id)
);

DROP PROCEDURE IF EXISTS insert_benchmark_record;

DELIMITER //
CREATE PROCEDURE insert_benchmark_record(
    IN p_test_id VARCHAR(100),
    IN p_request_id VARCHAR(100),
    IN p_value INTEGER,
    IN p_description TEXT,
    IN p_sent_at DATETIME,
    IN p_service_instance VARCHAR(100)
)
BEGIN
    INSERT INTO benchmark_records (test_id, request_id, value, description, sent_at, service_instance)
    VALUES (p_test_id, p_request_id, p_value, p_description, p_sent_at, p_service_instance);
END //
DELIMITER ;
