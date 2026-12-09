class car():
    def __init__(self, color, model):
        self.color = color
        self.model = model

    def show_traits(self):
        print("color:",self.color)
        print("model:",self.model)

class kid(car):
    def __init__(self,brand,color,model):
        self.brand = brand
        super().__init__(color, model)


    def show_traits(self):
        print("brand:",self.brand)
        super().show_traits()

    def fuel_type(self, fuel):
        print(self.model, "uses", fuel)

car7 = kid("land rover", "grey", "range rover")
car7.show_traits()
car7.fuel_type("petrol")
print("is car subclass of a land rover ", issubclass(kid,car))


