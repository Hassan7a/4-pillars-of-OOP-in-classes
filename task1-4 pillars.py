'''

Task #1

'''
class User:
    def __init__(self, name):
        self.name = name

    def welcome(self):
        return f"Hello, {self.name}"


class Device:
    def __init__(self, brand):
        self._brand = brand

    def get_brand(self):
        return self._brand

    def use(self):
        raise NotImplementedError("Each device must define how it is used")


class Phone(Device):
    def use(self):
        return "Making a call"


class Tablet(Device):
    def use(self):
        return "Watching a movie"


user = User("Lama")
print(user.welcome())

phone = Phone("Samsung")
tablet = Tablet("iPad")

for d in [phone, tablet]:
    print(d.get_brand(), "→", d.use())
