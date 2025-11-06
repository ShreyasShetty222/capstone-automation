CREATE VIEW IF NOT EXISTS ActiveCustomers AS
SELECT CustomerID, FirstName, LastName, Email, City
FROM customers
WHERE IsActive = 1;
