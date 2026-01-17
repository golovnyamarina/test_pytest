def add(a, b):
    """Возвращает сумму двух чисел"""
    return a + b

# even_odd.py
def is_even(number):
    """Проверяет, является ли число четным"""
    return number % 2 == 0

def find_max(numbers):
    """Находит максимальное число в списке"""
    if not numbers:  # если список пустой
        return None
    return max(numbers)

def greet(name):
    """Возвращает приветствие"""
    return f"Привет, {name}!"
