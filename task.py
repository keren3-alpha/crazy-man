# Below is a class for  Shoes
class Shoe:
    def __init__(self, name, fashion, sustainability, size, price, material, health ):
        self.name = name
        self.fashion = fashion
        self.sustainability = sustainability
        self.size = size
        self.price = price
        self.material = material
        self.health = health 
customer1 = Shoe("Carima sneakers", "Stylish", "Eco-friendly", 11, 199, "natural rubber", "Non-toxic")
print(customer1.name)
print(customer1.fashion)
print(customer1.sustainability)
print(customer1.size)
print(customer1.price)
print(customer1.material)
print(customer1.health)

# Below is a class for  flowers
class Flower:
    def __init__(self, name, color, scent, meaning, season, petals, symbolism ):
        self.name = name
        self.color= color
        self.scent = scent
        self.meaning = meaning
        self.season = season
        self.petals = petals
        self.symbolism = symbolism 
flowera = Flower("Rose", "Red", "Fragrant", "Love", "Spring", "Soft","beauty")
print(flowera.name)
print(flowera.color)
print(flowera.scent)
print(flowera.meaning)
print(flowera.season)
print(flowera.petals)
print(flowera.symbolism)

# Below is a class for  books
class Book:
    def __init__(self, tittle, author, genre, pages, publisher, year, awards ):
        self.tittle = tittle
        self.author = author
        self.genre = genre
        self.pages = pages
        self.publisher = publisher
        self.year = year
        self.awards = awards
alpha = Book("Mockingbird", "Roro", "classic", 281, "Lippincott", 1960, "puliter prize")
print(alpha.tittle)
print(alpha.author)
print(alpha.genre)
print(alpha.pages)
print(alpha.publisher)
print(alpha.year)
print(alpha.awards)

# Below is a class for  companies
class Company:
    def __init__(self, name, industry, founder, year, headquaters, products, revenue ):
        self.name = name
        self.industry = industry
        self.founder = founder
        self.year = year
        self.headquaters = headquaters
        self.products = products
        self.revenue = revenue 
reseachera = Company("Apple", "Technology", "Steve Jobs", 1967, "Cupertino", "iphones", "billions")
print(reseachera.name)
print(reseachera.industry)
print(reseachera.founder)
print(reseachera.year)
print(reseachera.headquaters)
print(reseachera.products)
print(reseachera.revenue)

# Below is a class for  houses
class House:
    def __init__(self, type, style, rooms, location, size, price, features):
        self.type = type
        self.style = style
        self.rooms = rooms
        self.location = location
        self.size = size
        self.price = price
        self.features = features 
buyer1 = House("Single family house", "Modern", 5, "Susurban", "200sqft", 5000000, "Pool,backyard")
print(buyer1.type)
print(buyer1.style)
print(buyer1.rooms)
print(buyer1.location)
print(buyer1.size)
print(buyer1.price)
print(buyer1.features)

# Below is a class for  Bed
class Bed:
    def __init__(self, type, material, style, comfort, size, mattress, features):
        self.type = type
        self.material = material
        self.style = style
        self.comfort = comfort
        self.size = size
        self.mattress = mattress
        self.features = features       
roro = Bed("Queen sized", "wood", "loft", "firm", "60 x 80", "memory foam", "Adjustable headboard")
print(roro.type)
print(roro.material)
print(roro.style)
print(roro.comfort)
print(roro.size)
print(roro.mattress)
print(roro.features)

# Below is a class for  Hair
class Hair:
    def __init__(self,color, length, texture, style, thickness, type, care):
        self.color = color
        self.length = length
        self.texture = texture
        self.style = style
        self.thickness = thickness
        self.type = type
        self.care = care
saloon = Hair("brown", "medium", "wavy", "loose curls", "thick", "2B", "regular trims")
print(saloon.color)
print(saloon.length)
print(saloon.texture)
print(saloon.style)
print(saloon.thickness)
print(saloon.type)
print(saloon.care)
