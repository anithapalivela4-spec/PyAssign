class Movie:

    def __init__(self, name, hero, heroine, rating):
        self.name = name
        self.hero = hero
        self.heroine = heroine
        self.rating = rating


# Create two objects
movie1 = Movie("RRR", "Ram Charan", "Alia Bhatt", 9.0)
movie2 = Movie("Pushpa", "Allu Arjun", "Rashmika", 8.5)


# Display details
print("Movie 1")
print("Name:", movie1.name)
print("Hero:", movie1.hero)
print("Heroine:", movie1.heroine)
print("Rating:", movie1.rating)

print()

print("Movie 2")
print("Name:", movie2.name)
print("Hero:", movie2.hero)
print("Heroine:", movie2.heroine)
print("Rating:", movie2.rating)