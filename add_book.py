from utils import books

def add():
    name = input("Enter book name: ").strip().upper()
    qty = int(input("Enter quantity: "))
    
    if name in books:
        books[name]["total"] += qty
    else:
        books[name] = {"total": qty, "issued": 0}
    
    print(f"{name} added successfully!")