from utils import books

def return_book():
    name = input("Enter book name to return: ").strip().upper()
    
    if name in books:
        if books[name]["issued"] > 0:
            books[name]["issued"] -= 1
            print(f"{name} returned successfully ✅")
        else:
            print("😂 Bro you never took this book!")
            print("System says: 'Nice imagination skill 🤣'")
    else:
        print("🤨 This book doesn't exist in our library!")