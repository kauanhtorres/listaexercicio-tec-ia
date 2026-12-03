 =====================================================================
 SCRIPT COMPLETO DE EXERCÍCIOS: CLASSICMODELS
 =====================================================================

USE classicmodels;

 =====================================================================
 PARTE 1: JUNÇÕES DE TABELAS (JOIN)
 =====================================================================

-- 1. INNER JOIN (Catálogo de Produtos)
SELECT 
    p.productName AS nome_produto,
    p.buyPrice AS preco_compra,
    pl.textDescription AS descricao_linha
FROM products AS p
INNER JOIN productlines AS pl 
    ON p.productLine = pl.productLine;

-- 2. INNER JOIN (Equipe e Escritórios)
SELECT 
    e.firstName AS primeiro_nome,
    e.lastName AS sobrenome,
    e.jobTitle AS cargo,
    o.city AS cidade_escritorio,
    o.country AS pais_escritorio
FROM employees AS e
INNER JOIN offices AS o 
    ON e.officeCode = o.officeCode;

-- 3. LEFT JOIN (Clientes e Pedidos)
SELECT 
    c.customerName AS nome_cliente,
    o.orderNumber AS numero_pedido,
    o.status AS status_pedido
FROM customers AS c
LEFT JOIN orders AS o 
    ON c.customerNumber = o.customerNumber;

-- 4. RIGHT JOIN (Representantes de Vendas)
SELECT 
    c.customerName AS nome_cliente,
    e.firstName AS primeiro_nome_funcionario,
    e.lastName AS sobrenome_funcionario
FROM customers AS c
RIGHT JOIN employees AS e 
    ON c.salesRepEmployeeNumber = e.employeeNumber;


-- =====================================================================
-- PARTE 2: SUBCONSULTAS NÃO CORRELACIONADAS (WHERE e FROM)
-- =====================================================================

-- 1. Subconsulta com IN
SELECT 
    c.customerName AS nome_cliente,
    c.country AS pais
FROM customers AS c
WHERE c.customerNumber IN (
    SELECT o.customerNumber 
    FROM orders AS o 
    WHERE o.status = 'Cancelled'
);

-- 2. Subconsulta com Operador de Comparação (> e AVG)
SELECT 
    c.customerName AS nome_cliente,
    c.country AS pais,
    c.creditLimit AS limite_credito
FROM customers AS c
WHERE c.creditLimit > (
    SELECT AVG(creditLimit) 
    FROM customers
);

-- 3. Subconsulta com NOT IN
SELECT 
    p.productCode AS codigo_produto,
    p.productName AS nome_produto
FROM products AS p
WHERE p.productCode NOT IN (
    SELECT DISTINCT od.productCode 
    FROM orderdetails AS od
);

-- 4. Subconsulta na Cláusula FROM (Tabela Derivada)
SELECT 
    MAX(sub.total_pedidos) AS maximo_pedidos,
    MIN(sub.total_pedidos) AS minimo_pedidos,
    FLOOR(AVG(sub.total_pedidos)) AS media_pedidos
FROM (
    SELECT COUNT(orderNumber) AS total_pedidos
    FROM orders
    GROUP BY customerNumber
) AS sub;


-- =====================================================================
-- PARTE 3: SUBCONSULTAS CORRELACIONADAS E EXISTS
-- =====================================================================

-- 1. Subconsulta Correlacionada
SELECT 
    p1.productName AS nome_produto,
    p1.productLine AS linha_produto,
    p1.MSRP AS preco_sugerido
FROM products AS p1
WHERE p1.MSRP > (
    SELECT AVG(p2.MSRP)
    FROM products AS p2
    WHERE p2.productLine = p1.productLine
);

-- 2. Subconsulta com EXISTS
SELECT 
    c.customerNumber AS codigo_cliente,
    c.customerName AS nome_cliente
FROM customers AS c
WHERE EXISTS (
    SELECT 1 
    FROM payments AS p
    WHERE p.customerNumber = c.customerNumber
      AND p.amount > 50000
);