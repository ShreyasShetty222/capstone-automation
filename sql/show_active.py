import sqlite3
conn = sqlite3.connect("bank_ecom.db")
cur = conn.cursor()
for row in cur.execute("SELECT * FROM ActiveCustomers ORDER BY CustomerID;"):
    print(row)
conn.close()
