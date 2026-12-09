class MyName:
    """Клас з індивідуальними завданнями.

    Кожен об'єкт зберігає ім'я користувача, свій порядковий номер
    і вміє будувати email та записувати себе у файл.
    """
    total_names = 0  # змінна класу: скільки об'єктів створено

    def __init__(self, name=None) -> None:
        """Ініціалізація: перевірка імені, велика перша літера, номер."""
        if name is None:
            name = "Anonymous"
        if not name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")
        # завжди з великої літери, решта букв залишається як є
        self.name = name[0].upper() + name[1:]
        MyName.total_names += 1
        self.my_id = MyName.total_names

    @property
    def whoami(self) -> str:
        """Повертає ім'я у вигляді речення."""
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        """Email із доменом за замовчуванням."""
        return self.create_email()

    @property
    def full_name(self) -> str:
        """Рядок у форматі "User #<id>: <name> (<email>)"."""
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def create_email(self, domain="itcollege.lviv.ua") -> str:
        """Email, домен після @ можна змінити."""
        return f"{self.name}@{domain}"

    def letters_count(self) -> int:
        """Кількість букв в імені."""
        return len(self.name)

    def save_to_file(self, filename="users.txt") -> None:
        """Дописує рядок із записом про користувача в кінець файлу."""
        with open(filename, "a", encoding="utf-8") as f:
            f.write(self.full_name + "\n")

    @classmethod
    def anonymous_user(cls):
        """Створює користувача з іменем Anonymous."""
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Hello to everyone!") -> str:
        """Привітання, текст можна передати аргументом."""
        return f"You say: {message}"


def main():
    names = ["Bohdan", "Marta", "artem", None]
    users = [MyName(n) for n in names]

    for user in users:
        print(user.full_name)
        print("  ім'я:", user.whoami, "| букв:", user.letters_count())
        print("  email:", user.create_email(), "|", user.create_email("gmail.com"))

    print(MyName.say_hello())
    print(MyName.say_hello("Привіт, ООП!"))
    print("Імен у списку:", len(names), "| створено об'єктів:", MyName.total_names)

    for bad in ("Ar7em", "Tom!", ""):
        try:
            MyName(bad)
        except ValueError as e:
            print(f"{bad!r} -> ValueError: {e}")

    open("users.txt", "w", encoding="utf-8").close()
    for user in users:
        user.save_to_file()
    print("Записано у users.txt:")
    print(open("users.txt", encoding="utf-8").read(), end="")


if __name__ == "__main__":
    main()
