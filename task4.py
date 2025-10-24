from abc import ABC, abstractmethod


class Printable(ABC):
    @abstractmethod
    def print_info(self):
        pass


class Book(Printable):
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year


    def info(self) -> str:
        return f"'{self.title}', автор книги: {self.author}, год: {self.year}"
    

    def print_info(self):
        print(self.info())
    

    def __str__(self) -> str:
        return f"'{self.title}', {self.author}, {self.year}"
    

    def __eq__(self, other) -> bool:
        if not isinstance(other, Book):
            return False
        return (self.title == other.title and 
                self.author == other.author and 
                self.year == other.year)
    

    @property
    def age(self) -> int:
        from datetime import datetime
        current_year = datetime.now().year
        return current_year - self.year


    @classmethod
    def from_string(cls, book_string: str):
        title, author, year = book_string.split(';')
        return cls(title, author, int(year))


book1 = Book("Война и мир", "Лев Толстой", 1869)
book2 = Book("1984", "Джордж Оруэлл", 1949)
book1.print_info()
book2.print_info()