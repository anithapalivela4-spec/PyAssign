class Computer:
    def process(self):
        print("Computer is processing")


class Laptop(Computer):
    def process(self):
        print("Laptop processes data")


class Desktop(Computer):
    def process(self):
        print("Desktop processes data")


class Server(Computer):
    def process(self):
        print("Server processes large amounts of data")


computers = [Laptop(), Desktop(), Server()]

for computer in computers:
    computer.process()