import datetime


class Artifact:
    def __init__(self, name, date):
        self.name = name
        self.date = date

    def __str__(self):
        return f"{self.name} ({self.date})"

    def calculate_age(self):
        return datetime.datetime.now().year - self.date


class Painting(Artifact):
    def __init__(self, name, date, artist, medium):
        super().__init__(name, date)
        self.artist = artist
        self.medium = medium

    def __str__(self):
        return f"{self.name} ({self.date}) - {self.medium} by {self.artist}"

    def is_oil(self):
        return self.medium.lower() == "oil"


class Sculpture(Artifact):
    def __init__(self, name, date, material, size):
        super().__init__(name, date)
        self.material = material
        self.size = size

    def is_old(self, limit=100):
        return self.calculate_age() > limit


class Building(Artifact):
    def __init__(self, name, date, architect, city):
        super().__init__(name, date)
        self.architect = architect
        self.city = city

    def __str__(self):
        return f"{self.name} ({self.date}) - {self.architect}, {self.city}"


def give_name_artifact():
    return f"artifact name: {__name__}"