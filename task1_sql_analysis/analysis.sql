CREATE DATABASE week2_assessment;

-- 1. Create customers table
CREATE TABLE customers (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    city VARCHAR(50)
);

-- 2. Create orders table
CREATE TABLE orders (
    id INT PRIMARY KEY,
    customer_id INT REFERENCES customers(id),
    amount NUMERIC(10,2),
    ordered_at DATE
);

-- 3. Create products table
CREATE TABLE products (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    attrs JSONB
);

INSERT INTO customers (id, name, city)
VALUES
(1, 'Arun', 'Chennai'),
(2, 'Priya', 'Mumbai'),
(3, 'Rahul', 'Chennai'),
(4, 'Divya', 'Bangalore');

INSERT INTO orders (id, customer_id, amount, ordered_at)
VALUES
(101, 1, 700, '2026-01-05'),
(102, 1, 600, '2026-02-10'),
(103, 2, 300, '2026-01-20'),
(104, 2, 800, '2026-02-15'),
(105, 3, 500, '2026-03-01'),
(106, 3, 900, '2026-03-10'),
(107, 4, 1200, '2026-03-15'),
(108, 4, 400, '2026-03-20'),
(109, 1, 350, '2026-04-01');

INSERT INTO products (id, name, attrs)
VALUES
(1, 'Laptop A', '{"brand":"Dell","ram":16}'),
(2, 'Laptop B', '{"brand":"HP","ram":8}')

SELECT*FROM customers;
SELECT *FROM orders;
SELECT *FROM products;

-- Query 1: Total sales per customer above 1000

SELECT
    c.id,
    c.name,
    SUM(o.amount) AS total_sales
FROM customers c
JOIN orders o
    ON c.id = o.customer_id
GROUP BY
    c.id,
    c.name
HAVING SUM(o.amount) > 1000
ORDER BY total_sales DESC;

-- Query 2: Customers who never ordered

SELECT
    c.id,
    c.name,
    c.city
FROM customers c
LEFT JOIN orders o
    ON c.id = o.customer_id
WHERE o.customer_id IS NULL;

INSERT INTO customers(id,name,city) VALUES (5,'Karthik','Chennai');

-- Query 3: Top customer per city using CTE

WITH customer_sales AS (
    SELECT
        c.id,
        c.name,
        c.city,
        SUM(o.amount) AS total_sales
    FROM customers c
    JOIN orders o
        ON c.id = o.customer_id
    GROUP BY
        c.id,
        c.name,
        c.city
),
ranked_customers AS (
    SELECT
        id,
        name,
        city,
        total_sales,
        ROW_NUMBER() OVER (
            PARTITION BY city
            ORDER BY total_sales DESC, id
        ) AS city_rank
    FROM customer_sales
)
SELECT
    name,
    city,
    total_sales
FROM ranked_customers
WHERE city_rank = 1
ORDER BY city;

-- Query 4: Rank orders and show previous order amount

SELECT
    id,
    customer_id,
    amount,
    ordered_at,

    ROW_NUMBER() OVER (
        PARTITION BY customer_id
        ORDER BY amount DESC
    ) AS order_rank,

    LAG(amount) OVER (
        PARTITION BY customer_id
        ORDER BY ordered_at
    ) AS previous_order_amount

FROM orders
ORDER BY customer_id, ordered_at;

-- Query 5: Find Dell products using JSONB

SELECT
    id,
    name,
    attrs
FROM products
WHERE attrs @> '{"brand": "Dell"}';