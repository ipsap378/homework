class Polygon:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
shape = Polygon(6, 3)
print("the dimentions are 6 by 3 so the area is " , shape.area())

