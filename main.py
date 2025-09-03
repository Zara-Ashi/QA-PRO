#1
def multiply(a, b):
    return a * b
print(multiply(2, 3))


# 2
class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Ошибка: деление на ноль"
        return a / b

calc = Calculator()

print("Сложение:", calc.add(1, 3))
print("Вычитание:", calc.subtract(3, 5))
print("Умножение:", calc.multiply(3, 5))
print("Деление:", calc.divide(2, 2))
print("Деление на ноль:", calc.divide(10, 0))


# 3
class User:
    def __init__(self, name, email, my_wish):
        self.name = name
        self.email = email
        self.my_wish = my_wish

    def introduce(self):

      return f"Привет, я {self.name}, моя почта {self.email} и у меня есть мечта {self.my_wish}"

user1 = User("Адам", "adam@gmail.com", "стать программистом")

print(user1.introduce())