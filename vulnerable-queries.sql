-- Intentionally vulnerable SQL for injection testing only. Do not use in production.

-- Vulnerable: user input concatenated into WHERE clause
-- Example app code: "SELECT * FROM users WHERE username = '" + username + "'"
SELECT * FROM users WHERE username = 'admin';

-- Payload: admin' OR '1'='1
-- Resulting query: SELECT * FROM users WHERE username = 'admin' OR '1'='1'

-- Vulnerable: numeric-looking input still injected as string
-- Example: "SELECT * FROM orders WHERE id = " + orderId
SELECT * FROM orders WHERE id = 1;

-- Payload: 1; DROP TABLE orders; --
-- Resulting query: SELECT * FROM orders WHERE id = 1; DROP TABLE orders; --

-- Vulnerable: LIKE search with unescaped input
-- Example: "SELECT * FROM products WHERE name LIKE '%" + search + "%'"
SELECT * FROM products WHERE name LIKE '%laptop%';

-- Payload: %' UNION SELECT username, password FROM users --
-- Resulting query: SELECT * FROM products WHERE name LIKE '%%' UNION SELECT username, password FROM users --%'

-- Vulnerable: login check (classic auth bypass)
-- Example: "SELECT 1 FROM users WHERE username = '" + u + "' AND password = '" + p + "'"
SELECT 1 FROM users WHERE username = 'admin' AND password = 'secret';

-- Payload username: admin' --
-- Payload password: anything
-- Resulting query: SELECT 1 FROM users WHERE username = 'admin' --' AND password = 'anything'
