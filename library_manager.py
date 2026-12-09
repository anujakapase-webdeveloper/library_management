
import csv
import os

from book import Book


class LibraryManager:

    def __init__(self):
        self.filename = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "books.csv"
        )
        self.create_file()

    # Create CSV file

    def create_file(self):
        if not os.path.exists(self.filename):
            with open(self.filename, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "ID", "Title", "Author",
                    "Category", "Price", "Status"
                ])

    # Read all books

    def read_books(self):
        with open(self.filename, "r", newline="") as file:
            reader = csv.DictReader(file)
            return list(reader)

    # Write books into CSV

    def write_books(self, books):
        fieldnames = [
            "ID", "Title", "Author",
            "Category", "Price", "Status"
        ]

        with open(self.filename, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(books)


    # Add a new book

    def add_book(self, book):
        bid = book.get_book_id().strip()

        if not bid:
            print("Book ID cannot be empty.")
            return

        books = self.read_books()

        for row in books:
            if row["ID"].strip() == bid:
                print("Book ID already exists!")
                return

        books.append(book.to_dict())
        self.write_books(books)

        print("Book Added Successfully!")

    # View all books

    def view_books(self):
        books = self.read_books()

        if not books:
            print("No books found.")
            return

        print("\n========== BOOK RECORDS ==========")

        for row in books:
            book = Book(
                row["ID"],
                row["Title"],
                row["Author"],
                row["Category"],
                float(row["Price"])
            )

            book.set_status(row["Status"])
            book.display()


    # Search book

    def search_book(self, bid):
        books = self.read_books()

        for row in books:
            if row["ID"].strip() == bid.strip():

                book = Book(
                    row["ID"],
                    row["Title"],
                    row["Author"],
                    row["Category"],
                    float(row["Price"])
                )

                book.set_status(row["Status"])

                print("\nBook Found!")
                book.display()
                return

        print("Book Not Found!")

    # Update book

    def update_book(self, bid):
        books = self.read_books()

        for row in books:
            if row["ID"].strip() == bid.strip():

                print("\nEnter Updated Details")

                title = input("Enter New Title: ").strip()
                author = input("Enter New Author: ").strip()
                category = input("Enter New Category: ").strip()
                price = float(input("Enter New Price: "))

                if not title or not author or not category:
                    print("All fields are required.")
                    return

                if price < 0:
                    print("Price cannot be negative.")
                    return

                row["Title"] = title
                row["Author"] = author
                row["Category"] = category
                row["Price"] = str(price)

                self.write_books(books)

                print("Book Updated Successfully!")
                return

        print("Book Not Found!")


    # Issue book

    def issue_book(self, bid):
        books = self.read_books()

        for row in books:
            if row["ID"].strip() == bid.strip():

                if row["Status"] == "Issued":
                    print("Book is already issued!")
                    return

                row["Status"] = "Issued"
                self.write_books(books)

                print("Book Issued Successfully!")
                return

        print("Book Not Found!")

    # Return book

    def return_book(self, bid):
        books = self.read_books()

        for row in books:
            if row["ID"].strip() == bid.strip():

                if row["Status"] == "Available":
                    print("Book is already available!")
                    return

                row["Status"] = "Available"
                self.write_books(books)

                print("Book Returned Successfully!")
                return

        print("Book Not Found!")



    # Delete book

    def delete_book(self, bid):
        books = self.read_books()

        updated_books = [
            row for row in books
            if row["ID"].strip() != bid.strip()
        ]

        if len(books) == len(updated_books):
            print("Book Not Found!")
            return

        self.write_books(updated_books)

        print("Book Deleted Successfully!")
