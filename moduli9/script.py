class Book:
    def __init__(self, title, author, pages, price, year):
        self.title = title
        self.author = author
        self.pages = pages
        self.price = price
        self.year = year

    def read(self):
        print('A book can be read by people')

    def buy(self):
        print('The book has been purchased')
        self.price -= 2

    def add_pages(self):
        print('New pages have been added')
        self.pages += 10


b1 = Book('Harry Potter', 'Fantastic Mr. Fox', 300, 15, 1997)

b1.read()
print(b1.price)

b1.buy()
print(b1.price)

b1.add_pages()
print(b1.pages)