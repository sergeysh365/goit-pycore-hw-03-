# A function that generates a set of unique random numbers for lotteries
import random

lottery_numbers = [] # Список для зберігання лотерейних номерів

def get_ticket_numbers(min_num: int, max_num: int, quantity: int) -> list:
    # Перевірка вхідних параметрів функції
    if ((min_num < 1) or (max_num > 1000) or (quantity < 1 or quantity > (max_num - min_num + 1))):
        print("Invalid input parameters.")
        return [] # Повертаємо порожній список, якщо параметри некоректні
    else:
        while len(lottery_numbers) < quantity:
            numbers = random.sample(range(min_num, max_num + 1), quantity)
            lottery_numbers.extend(numbers)
            return sorted(lottery_numbers)

lottery_numbers = get_ticket_numbers(1, 49, 6)
print("Ваші лотерейні числа:", lottery_numbers)