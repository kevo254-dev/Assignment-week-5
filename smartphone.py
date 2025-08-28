# smartphone.py

class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage

    def call(self, number):
        return f"{self.brand} {self.model} is calling {number}..."

    def info(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage."


# Inheritance (Polymorphism & Encapsulation Example)
class AndroidPhone(Smartphone):
    def __init__(self, brand, model, storage, android_version):
        super().__init__(brand, model, storage)
        self.android_version = android_version

    def info(self):
        return f"{super().info()} Runs Android {self.android_version}."


class iPhone(Smartphone):
    def __init__(self, model, storage, ios_version):
        super().__init__("Apple", model, storage)
        self.ios_version = ios_version

    def info(self):
        return f"{super().info()} Runs iOS {self.ios_version}."


# Example usage
if __name__ == "__main__":
    phone1 = AndroidPhone("Samsung", "Galaxy S25", 256, "15")
    phone2 = iPhone("iPhone 16 Pro", 512, "19")

    print(phone1.call("+254700123456"))
    print(phone1.info())

    print(phone2.call("+254701234567"))
    print(phone2.info())
