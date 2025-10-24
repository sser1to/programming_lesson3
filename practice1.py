class Employee:
    """Родительский класс для сотрудников"""
    
    def __init__(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary
    

    def calculate_salary(self):
        """Метод расчета зарплаты"""
        return self.base_salary
    

    def get_info(self):
        """Получить информацию о сотруднике"""
        return f"Сотрудник: {self.name}, Зарплата: {self.calculate_salary():.2f} руб."
    
    
    def __str__(self):
        return f"{self.__class__.__name__}: {self.name}"


class Manager(Employee):
    """Менеджер - получает базовую зарплату + бонус за управление командой"""

    def __init__(self, name, base_salary, team_size, bonus_per_person=5000):
        super().__init__(name, base_salary)
        self.team_size = team_size
        self.bonus_per_person = bonus_per_person
    

    def calculate_salary(self):
        """Зарплата менеджера = базовая зарплата + бонус за каждого члена команды"""
        team_bonus = self.team_size * self.bonus_per_person
        return self.base_salary + team_bonus


class Developer(Employee):
    """Разработчик - получает базовую зарплату + надбавку за уровень квалификации"""

    def __init__(self, name, base_salary, level='Junior', projects_completed=0):
        super().__init__(name, base_salary)
        self.level = level
        self.projects_completed = projects_completed
        self.level_multipliers = {
            'Junior': 1.0,
            'Middle': 1.3,
            'Senior': 1.6,
            'Lead': 2.0
        }
    

    def calculate_salary(self):
        """Зарплата разработчика = базовая зарплата * коэффициент уровня + бонус за проекты"""
        level_multiplier = self.level_multipliers.get(self.level, 1.0)
        project_bonus = self.projects_completed * 3000
        return self.base_salary * level_multiplier + project_bonus

if __name__ == "__main__":
    # Тестирование
    employee1 = Employee("Иван Иванов", 50000)
    print(employee1.get_info())

    manager1 = Manager("Анна Петрова", 80000, 5)
    print(manager1.get_info())

    manager2 = Manager("Сергей Сидоров", 90000, 10, 6000)
    print(manager2.get_info())

    dev1 = Developer("Алексей Смирнов", 60000, 'Junior', 2)
    print(dev1.get_info())

    dev2 = Developer("Мария Козлова", 60000, 'Middle', 5)
    print(dev2.get_info())

    dev3 = Developer("Дмитрий Попов", 60000, 'Senior', 8)
    print(dev3.get_info())