def profile(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

profile(
    name="Bhaskar",
    age=21,
    city="Vijayawada",
    course="Python"
)