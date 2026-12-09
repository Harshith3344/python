class FamilyMember:
    def __init__(self, eye_color, height):
        self.eye_color = eye_color
        self.height = height

    def show_traits(self):
        print("Eye color:", self.eye_color)
        print("Height:", self.height)


class kid(FamilyMember):
    def __init__(self, name, age, eye_color, height):
        self.name = name
        self.age = age
        super().__init__(eye_color, height)

    def show_traits(self):
        print("Name:", self.name)
        print("Age:", self.age)
        super().show_traits()

    def favourite_hobby(self, hobby):
        print(self.name ,"s favourite hobby is", hobby)

kid1 = kid("harshith", 13, "black", 5.7)
kid1.show_traits()
kid1.favourite_hobby("playing cricket")

print("is kid subclass of family member?", issubclass(kid,FamilyMember))



