use benchmark;

-- Cuántos registros se insertaron
SELECT COUNT(*) AS total_insertados
FROM benchmark_records
WHERE test_id = 'benchmark-api4-10000-001';



-- verificar distribución de inserts por instancia:

SELECT service_instance, COUNT(*) AS total_insertados
FROM benchmark_records
WHERE test_id = 'benchmark-api4-10000-001'
GROUP BY service_instance
ORDER BY service_instance;


-- Para buscar un request puntual:

SELECT *
FROM benchmark_records
WHERE test_id = 'benchmark-api4-10000-001'
AND request_id = 'REQ-000785';

