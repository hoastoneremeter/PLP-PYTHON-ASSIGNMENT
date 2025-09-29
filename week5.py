class Smartphone:
    def __init__(self, brand, model):  # Fixed method definition and added colon
        self.brand = brand
        self.model = model

    def phone_info(self):
        print(f"I am using {self.brand} of {self.model} model.")  # Improved string formatting

phone = Smartphone("Infinix", "Smart 7 Plus")  # Moved outside class
phone.phone_info()
