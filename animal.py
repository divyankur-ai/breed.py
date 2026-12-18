class dog:
    species = "water"
    def __init__(self, name , breed):
        self.name = name
        self.breed = breed

d1 = dog("sheru" , "labrador")
d2 = dog("vikey", "dont")

print(d1.name, d1.breed, d1.species)
print(d2.name, d2.breed, d2.species)