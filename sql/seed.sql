INSERT INTO customers (CustomerID, FirstName, LastName, Email, City, IsActive) VALUES
(101, "John",   "Doe",     "john.doe@example.com",   "New York", 1),
(102, "Emma",   "Smith",   "emma.smith@example.com", "London",   1),
(103, "Raj",    "Kumar",   "raj.kumar@example.com",  "Bangalore",1),
(104, "Sophia", "Johnson", "sophia.johnson@example.com","Sydney",1),
(105, "Liam",   "Brown",   "liam.brown@example.com", "Toronto",  1);

INSERT INTO orders (OrderID, CustomerID, Product, Amount) VALUES
(1001, 101, "Headphones", 79.99),
(1002, 102, "Keyboard",   49.50),
(1003, 103, "Shoes",      89.00),
(1004, 103, "Backpack",   59.00),
(1005, 105, "Watch",     120.00);
