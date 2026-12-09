
from book import Book
from library_manager import LibraryManager


manager = LibraryManager()


def main():

    while True:

        print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Update Book")
        print("5. Issue Book")
        print("6. Return Book")
        print("7. Delete Book")
        print("8. Exit")

        choice = input("\nEnter Your Choice: ").strip()

        try:

            if choice == "1":

                bid = input("Enter Book ID: ").strip()
                title = input("Enter Book Title: ").strip()
                author = input("Enter Author Name: ").strip()
                category = input("Enter Category: ").strip()
                price = float(input("Enter Book Price: "))

                if not bid or not title or not author or not category:
                    print("All fields are required.")
                    continue

                if price < 0:
                    print("Price cannot be negative.")
                    continue

                book = Book(bid, title, author, category, price)
                manager.add_book(book)

            elif choice == "2":

                manager.view_books()

            elif choice == "3":

                bid = input("Enter Book ID: ").strip()
                manager.search_book(bid)

            elif choice == "4":

                bid = input("Enter Book ID to Update: ").strip()
                manager.update_book(bid)

            elif choice == "5":

                bid = input("Enter Book ID to Issue: ").strip()
                manager.issue_book(bid)

            elif choice == "6":

                bid = input("Enter Book ID to Return: ").strip()
                manager.return_book(bid)

            elif choice == "7":

                bid = input("Enter Book ID to Delete: ").strip()
                manager.delete_book(bid)

            elif choice == "8":

                print("Thank You! Library Application Closed.")
                break

            else:

                print("Invalid Choice! Please select 1 to 8.")

        except ValueError:
            print("Invalid Input! Please enter valid values.")

        except OSError as error:
            print("File Error:", error)


if __name__ == "__main__":
    main()
