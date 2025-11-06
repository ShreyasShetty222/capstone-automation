PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS customers (
  CustomerID   INTEGER PRIMARY KEY,
  FirstName    TEXT NOT NULL,
  LastName     TEXT NOT NULL,
  Email        TEXT UNIQUE NOT NULL,
  City         TEXT,
  IsActive     INTEGER DEFAULT 1,
  CreatedAt    TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS orders (
  OrderID    INTEGER PRIMARY KEY,
  CustomerID INTEGER NOT NULL,
  Product    TEXT NOT NULL,
  Amount     REAL NOT NULL,
  OrderDate  TEXT DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (CustomerID) REFERENCES customers(CustomerID)
);
