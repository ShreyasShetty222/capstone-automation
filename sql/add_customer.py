import argparse, sqlite3
DB = "bank_ecom.db"
def add_customer(first, last, email, city, active):
    conn = sqlite3.connect(DB)
    try:
        with conn:
            conn.execute("""
                INSERT INTO customers (FirstName, LastName, Email, City, IsActive)
                VALUES (?, ?, ?, ?, ?)
            """, (first, last, email, city, 1 if active else 0))
        print(f"Added customer: {first} {last} <{email}> ({city}) Active={bool(active)}")
    except sqlite3.IntegrityError as e:
        print(f"Error: {e} (email might already exist)")
    finally:
        conn.close()
if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Add a new customer to SQLite DB")
    p.add_argument("--first", required=True)
    p.add_argument("--last",  required=True)
    p.add_argument("--email", required=True)
    p.add_argument("--city",  default="")
    p.add_argument("--active", type=int, choices=[0,1], default=1)
    args = p.parse_args()
    add_customer(args.first, args.last, args.email, args.city, args.active)
