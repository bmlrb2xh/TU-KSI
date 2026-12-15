class Product:
    id_num: int
    type: str
    brand: str
    price: float
    quantity: int
    
    def __init__(self, id_num: int, type: str, brand: str, price: float, quantity: int):
        self.id_num = id_num
        self.type = type
        self.brand = brand
        self.price = price
        self.quantity = quantity
    
    def info(self) -> None:
        print("Product information:")
        print("ID:", self.id_num)
        print("Type:", self.type)
        print("Brand:", self.brand)
        print("Price:", self.price)
        print("Quantity:", self.quantity)
    
    def discount(self) -> None:
        if 35 <= self.price <= 55:
            self.price *= 0.8
        elif 20 <= self.price < 35:
            self.price *= 0.9
    
    def __str__(self):
        return f"{self.id_num}, {self.type}, {self.brand}, {self.price}, {self.quantity}"
    
class Phone(Product):
    model: str
    color: str
    manufact_year: int

    def __init__(self, id_num: int, type: str, brand: str, price: float, quantity: int, model: str, color: str, manufact_year: int):
        super().__init__(id_num, type, brand, price, quantity)
        self.model = model
        self.color = color
        self.manufact_year = manufact_year
    
    def info(self) -> None:
        super().info()
        print("Phone information:")
        print("Model:", self.model)
        print("Color:", self.color)
        print("Manufacturing year:", self.manufact_year)
    
    def discount(self) -> None:
        super().discount()
        if 2022 <= self.manufact_year <= 2025:
            self.price *= 0.95
        elif self.manufact_year < 2022:
            self.price *= 0.9
    
    def __str__(self):
        return f"{super().__str__()}, {self.model}, {self.color}, {self.manufact_year}"

def search_by_id(phones_list: list[Phone], code: int) -> None:
    for phone in phones_list:
        if phone.id_num == code:
            phone.info()
            return
    print("No phone found with ID:", code)

def cheapest_by_brand(phones_list: list[Phone], brand: str) -> Phone:
    phones_from_brand: list[Phone] = list(filter(lambda phone: phone.brand == brand, phones_list))
    if len(phones_from_brand) > 0:
        return min(phones_from_brand, key = lambda phone: phone.price)
    else:
        print("No phones found from the brand:", brand)
        return None

def sort_products(phones_list: list[Phone]) -> None:
    phones_list.sort(key = lambda phone: phone.price, reverse = True)
    for phone in phones_list:
        print(phone)

if __name__ == "__main__":
    phones_list: list[Phone] = list()
    try:
        s: int = int(input("Number of phones: "))
        for i in range(s):
            print(f"Phone {i + 1}:")
            id_num: int = int(input("ID: "))
            type: str = str(input("Type: "))
            brand: str = str(input("Brand: "))
            price: float = float(input("Price: "))
            quantity: int = int(input("Quantity: "))
            model: str = str(input("Model: "))
            color: str = str(input("Color: "))
            manufact_year: int = int(input("Manufacturing year: "))
            phones_list.append(Phone(id_num, type, brand, price, quantity, model, color, manufact_year))
    except TypeError:
        print("Invalid type")
    except ValueError:
        print("Invalid value")
    except Exception as ex:
        print("Unexpected error:", ex)
