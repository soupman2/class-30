class book():
    def __init__(self, name, author, pages):
        self.name=name
        self.author=author
        self.pages=pages
    def __len__(self):
        return self.pages


x=book("science book", "anonymous person",100)
print(len(x))


