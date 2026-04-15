import csv
import json
import os

file_name = "books1.csv"

def load_books():
    books = []
    if os.path.exists(file_name):
        with open(file_name, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                books.append(row)
    return books

def save_books(books):
    with open(file_name, "w", newline="") as file:
        fieldnames = ["ID", "Title", "Author", "Status"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for book in books:
            writer.writerow(book)

def add_book(books):
    book = {
        "ID": input("Enter ID: "),
        "Title": input("Enter Title: "),
        "Author": input("Enter Author: "),
        "Status": "Available"
    }
    books.append(book)
    save_books(books)
    print("Book added")

def view_books(books):
    if not books:
        print("No books found")
        return
    for b in books:
        print(b["ID"], b["Title"], b["Author"], b["Status"])

def issue_book(books):
    bid = input("Enter Book ID: ")
    for b in books:
        if b["ID"] == bid and b["Status"] == "Available":
            b["Status"] = "Issued"
            save_books(books)
            print("Book issued")
            return
    print("Book not available")

def return_book(books):
    bid = input("Enter Book ID: ")
    for b in books:
        if b["ID"] == bid and b["Status"] == "Issued":
            b["Status"] = "Available"
            save_books(books)
            print("Book returned")
            return
    print("Invalid ID")

def process_data(books):
    total = len(books)
    available = sum(1 for b in books if b["Status"] == "Available")
    issued = sum(1 for b in books if b["Status"] == "Issued")

    result = {
        "Total Books": total,
        "Available Books": available,
        "Issued Books": issued
    }

    with open("report.json", "w") as file:
        json.dump(result, file, indent=4)

    print("Report generated")

books = load_books()

while True:
    print("\n1 Add Book")
    print("2 View Books")
    print("3 Issue Book")
    print("4 Return Book")
    print("5 Process Data")
    print("6 Exit")

    ch = input("Enter choice: ")

    if ch == "1":
        add_book(books)
    elif ch == "2":
        view_books(books)
    elif ch == "3":
        issue_book(books)
    elif ch == "4":
        return_book(books)
    elif ch == "5":
        process_data(books)
    elif ch == "6":
        print("Exiting")
        break
    else:
        print("Invalid choice")
