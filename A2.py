class USA():
    def capital(self):
        print("Wshington.D.C")
    def language(self):
        print("english")
class India():
    def capital(self):
        print("New Delhi")
    def language(self):
        print("Hindi")
obj_USA=USA()
obj_India=India()
for country in (obj_USA, obj_India):
    country.capital()
    country.language()
    print("")