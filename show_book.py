from utils import books

def show():
    if not books:
        print("Library is empty 😢")
        return
    
    print("\nAvailable Books:")
    for book, data in books.items():
        available = data["total"] - data["issued"]
        print(f"{book} -> Total: {data['total']}, Issued: {data['issued']}, Available: {available}")