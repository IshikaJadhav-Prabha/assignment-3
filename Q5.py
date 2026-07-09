class Book:

    library_name = "City Library"

    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author

    def display_book_info(self):
        print("Book ID:", self.book_id)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Library:", Book.library_name)
        print()

    @classmethod
    def change_library_name(cls, new_name):
        cls.library_name = new_name


b1 = Book(1, "Python Basics", "Rohit")
b2 = Book(2, "Java Programming", "Amit")
b3 = Book(3, "C Language", "Ishika")

print("Before Changing Library Name")
b1.display_book_info()
b2.display_book_info()
b3.display_book_info()

Book.change_library_name("Knowledge Library")

print("After Changing Library Name")
b1.display_book_info()
b2.display_book_info()
b3.display_book_info()