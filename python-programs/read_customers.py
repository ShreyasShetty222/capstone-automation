import csv

file_path = "customers.csv"
customers = []

# Read CSV file safely (strip spaces)
with open(file_path, newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)
    for row in reader:
        # Clean keys and values
        cleaned = {k.strip(): v.strip() for k, v in row.items()}
        customers.append(cleaned)

# Print customer details
print("Customer List:")
for c in customers:
    print(f"{c['CustomerID']} - {c['FirstName']} {c['LastName']} ({c['Email']}) from {c['City']}")

customer_ids = [c["CustomerID"] for c in customers]
unique_cities = {c["City"] for c in customers}
email_map = {c["Email"]: c["FirstName"] for c in customers}

print("\nCustomer IDs (List):", customer_ids)
print("Unique Cities (Set):", unique_cities)
print("Email → Name Mapping (Dictionary):", email_map)
