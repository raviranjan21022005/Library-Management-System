from utils import books

def issue():
    name = input("Enter book name to issue: ").strip().upper()
    
    if name in books:
        available = books[name]["total"] - books[name]["issued"]
        
        if available > 0:
            books[name]["issued"] += 1
            print(f"{name} issued successfully 📖")
        else:
            print("No copies available 😓")
    else:
        print("Book not found ❌")