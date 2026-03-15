class TestCase:

    def __init__(self, name, area, status):
        self.name = name
        self.area = area
        self.status = status

    def to_list(self):
        return [self.name, self.area, self.status]

    def show(self):
        print(self.name + " | " + self.area + " | " + self.status)