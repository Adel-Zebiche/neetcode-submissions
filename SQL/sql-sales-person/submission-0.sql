SELECT p.name
FROM sales_person p
WHERE p.sales_id NOT IN (
    SELECT o.sales_id
    FROM orders o
    LEFT JOIN company c ON c.com_id = o.com_id
    WHERE c.name = 'CRIMSON'
)