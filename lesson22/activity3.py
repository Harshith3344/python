class parrot:
    species = "bird"

    def __init__(self,name,age):
        self.name = name
        self.age = age

blu = parrot("blu", 7)
woo= parrot("woo", 10)

print("name and age of bird1 is", blu.name, "and", blu.age, "and species are", blu.species,"name and age of bird2 is", woo.name, "and", woo.age, "and species are", woo.species)