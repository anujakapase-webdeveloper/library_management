
class Book:

    def __init__(self, book_id, title, author, category, price):
        self.__book_id = book_id
        self.__title = title
        self.__author = author
        self.__category = category
        self.__price = price
        self.__status = "Available"

    # Getter methods

    def get_book_id(self):
        return self.__book_id

    def get_title(self):
        return self.__title

    def get_author(self):
        return self.__author

    def get_category(self):
        return self.__category

    def get_price(self):
        return self.__price

    def get_status(self):
        return self.__status

    # Setter methods

    def set_title(self, title):
        self.__title = title

    def set_author(self, author):
        self.__author = author

    def set_category(self, category):
        self.__category = category

    def set_price(self, price):
        self.__price = price

    def set_status(self, status):
        self.__status = status

    # Display book details

    def display(self):
        print("-" * 40)
        print("Book ID  :", self.__book_id)
        print("Title    :", self.__title)
        print("Author   :", self.__author)
        print("Category :", self.__category)
        print("Price    :", self.__price)
        print("Status   :", self.__status)
        print("-" * 40)

    # Convert object into dictionary

    def to_dict(self):
        return {
            "ID": self.__book_id,
            "Title": self.__title,
            "Author": self.__author,
            "Category": self.__category,
            "Price": self.__price,
            "Status": self.__status
        }
