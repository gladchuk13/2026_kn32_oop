class Student:
    """Простий клас студента з конструктором."""

    def __init__(self, name, group, year=1):
        # конструктор: викликається автоматично при створенні об'єкта
        self.name = name
        self.group = group
        self.year = year

    def info(self):
        return f"{self.name}, група {self.group}, {self.year} курс"


if __name__ == "__main__":
    s1 = Student("Артем", "КН-32", 2)
    s2 = Student("Іван", "КН-32")
    print(s1.info())
    print(s2.info())
    print(s1.name, s1.group)
