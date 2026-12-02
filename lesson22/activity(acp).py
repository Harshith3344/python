class pet:
    def __init__(self, name, species):
        self.name = name
        self.species = species

brownie = pet("Brownie", "dog")
tommy = pet("Tommy", "cat")

pet_dict = {"pet1":{"name": brownie.name, "species": brownie.species},"pet2":{"name":tommy.name, "species": tommy.species}}

print(pet_dict)