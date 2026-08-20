class Keyboard:
    def type(self):
        print("Typing...")


class Laptop:
    def __init__(self):
        self.keyboard = Keyboard()


laptop = Laptop()
laptop.keyboard.type()