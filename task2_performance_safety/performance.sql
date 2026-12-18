
CREATE TABLE performance_test (
    id INT PRIMARY KEY,
    employee_name VARCHAR(50),
    salary INT
);
-- Insert 200000 records

INSERT INTO performance_test (id, employee_name, salary)
SELECT
    n,
    'Employee_' || n,
    (n % 100000) + 20000
FROM generate_series(1, 200000) AS n;

SELECT COUNT(*) FROM performance_test;

-- spet2
EXPLAIN ANALYZE
SELECT * FROM performance_test
WHERE salary =50000;

--step3
CREATE INDEX idx_performance_salary
ON performance_test(salary);

EXPLAIN ANALYZE
SELECT * FROM performance_test
WHERE salary =50000;

ANALYZE performance_test;

