class India:
    def Capitial(self):
        print("New Dehli is the capitial of India")
    def Language(self):
        print("Hindi is the most common language in India")
    def Type(self):
        print("India is a developing country")

class USA:
    def Capitial(self):
        print("Washington,D.C is the capitial of USA")
    def Language(self):
        print("English is the primary language in USA")
    def Type(self):
        print("USA is a developed country")
obj_india=India()
obj_usa=USA()

for country in (obj_india,obj_usa):
    country.Capitial()
    country.Language()
    country.Type()