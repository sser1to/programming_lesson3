class Vehicle:
    """Родительский класс для всех транспортных средств"""

    def __init__(self, brand, model, year, max_speed):
        self.brand = brand
        self.model = model
        self.year = year
        self.max_speed = max_speed
    

    def get_description(self):
        return (f"Транспортное средство: {self.brand} {self.model}, "
                f"Год выпуска: {self.year}, Макс. скорость: {self.max_speed} км/ч")
    

    def __str__(self):
        return f"{self.brand} {self.model}"


class Car(Vehicle):
    """Класс автомобиля"""
    
    def __init__(self, brand, model, year, max_speed, num_doors, fuel_type):
        super().__init__(brand, model, year, max_speed)
        self.num_doors = num_doors
        self.fuel_type = fuel_type
    

    def get_description(self):
        return (f"Автомобиль: {self.brand} {self.model} ({self.year} г.)\n"
                f"Тип топлива: {self.fuel_type}\n"
                f"Количество дверей: {self.num_doors}\n"
                f"Максимальная скорость: {self.max_speed} км/ч")


class Motorcycle(Vehicle):
    """Класс мотоцикла"""
    
    def __init__(self, brand, model, year, max_speed, engine_volume, has_sidecar=False):
        super().__init__(brand, model, year, max_speed)
        self.engine_volume = engine_volume
        self.has_sidecar = has_sidecar
    

    def get_description(self):     
        sidecar_info = "с коляской" if self.has_sidecar else "без коляски"
        return (f"Мотоцикл: {self.brand} {self.model} ({self.year} г.)\n"
                f"Объем двигателя: {self.engine_volume} куб.см\n"
                f"Конфигурация: {sidecar_info}\n"
                f"Максимальная скорость: {self.max_speed} км/ч")


class Truck(Vehicle):
    """Класс грузовика"""
    
    def __init__(self, brand, model, year, max_speed, load_capacity, num_axles):
        super().__init__(brand, model, year, max_speed)
        self.load_capacity = load_capacity
        self.num_axles = num_axles
    
    
    def get_description(self):
        return (f"Грузовик: {self.brand} {self.model} ({self.year} г.)\n"
                f"Грузоподъемность: {self.load_capacity} тонн\n"
                f"Количество осей: {self.num_axles}\n"
                f"Максимальная скорость: {self.max_speed} км/ч")

if __name__ == "__main__":
    # Тестирование
    car = Car("Toyota", "Camry", 2023, 210, 4, "Бензин")
    motorcycle = Motorcycle("Harley-Davidson", "Street 750", 2022, 180, 749, False)
    truck = Truck("Volvo", "FH16", 2023, 140, 25, 3)

    print(car.get_description())
    print('----------------')
    print(motorcycle.get_description())
    print('----------------')
    print(truck.get_description())