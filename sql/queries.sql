-- Basic SELECT
SELECT CustomerID, FirstName, LastName, Email, City FROM customers ORDER BY CustomerID;

-- UPDATE (change city)
UPDATE customers SET City = "Mumbai" WHERE Email = "raj.kumar@example.com";

-- DELETE (soft-delete style: mark inactive)
UPDATE customers SET IsActive = 0 WHERE Email = "sophia.johnson@example.com";

-- JOIN (customers + orders)
SELECT c.CustomerID, c.FirstName, c.LastName, o.OrderID, o.Product, o.Amount
FROM customers c
LEFT JOIN orders o ON o.CustomerID = c.CustomerID
ORDER BY c.CustomerID, o.OrderID;
