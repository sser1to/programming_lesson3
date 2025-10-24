class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year


    def info(self) -> str:
        return f"'{self.title}', автор книги: {self.author}, год: {self.year}"
    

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
print(book1.info())
print(book2.info())
print(book1)   
print(book2)

print(f"book1 == book2: {book1 == book2}")

print(f"Возраст книги '{book1.title}': {book1.age} лет")
print(f"Возраст книги '{book2.title}': {book2.age} лет")

book3 = Book.from_string("Мастер и Маргарита; Михаил Булгаков; 1967")
print(book3)
print(f"Возраст книги: {book3.age} лет")