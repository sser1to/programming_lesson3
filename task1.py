class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year


    def info(self) -> str:
        return f"'{self.title}', автор книги: {self.author}, год: {self.year}"


book1 = Book("Война и мир", "Лев Толстой", 1869)
book2 = Book("1984", "Джордж Оруэлл", 1949)
print(book1.info())
print(book2.info())