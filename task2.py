class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year


    def info(self) -> str:
        return f"'{self.title}', автор книги: {self.author}, год: {self.year}"


class Ebook(Book):
    def __init__(self, title, author, year, format):
        super().__init__(title, author, year)
        self.format = format


    def info(self) -> str:
        base_info = super().info()
        return f"{base_info}, формат: {self.format}"


book1 = Ebook("Война и мир", "Лев Толстой", 1869, "PDF")
book2 = Ebook("1984", "Джордж Оруэлл", 1949, "Бумажная")
print(book1.info())
print(book2.info())