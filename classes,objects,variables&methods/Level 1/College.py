class College:

    def __init__(self, name, location, course):
        self.name = name
        self.location = location
        self.course = course


# Create three objects
college1 = College("ABC College", "Vijayawada", "BCA")
college2 = College("XYZ College", "Hyderabad", "B.Tech")
college3 = College("DEF College", "Chennai", "MBA")


# Display details
print(college1.name, college1.location, college1.course)
print(college2.name, college2.location, college2.course)
print(college3.name, college3.location, college3.course)