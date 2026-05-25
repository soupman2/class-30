class student:
    __schoolname= "attributeError school"

    def __init__(self, name, age):
        self.name=name
    def __display(self):
        print("private method")
    def nopersonknow(self):
        print("school name is",self.__schoolname)


std= student('surya', 13)
#print(std.__schoolname) 
#std.__display()
std.nopersonknow()