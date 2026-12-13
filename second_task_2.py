# A function that generates a set of unique random numbers for lotteries
import random

lottery_numbers = set() # Множина для зберігання унікальних лотерейних номерів

def get_ticket_numbers(min_num, max_num, quantity):

    # Перевірка вхідних параметрів функції
    if ((min_num < 1) or (max_num > 1000) or (quantity < 1 or quantity > (max_num - min_num + 1))):
        print("Invalid input parameters.")
        return [] # Повертаємо порожній список, якщо параметри некоректні
    else:
        while len(lottery_numbers) < quantity:
            numbers = random.sample(range(min_num, max_num + 1), quantity)
            lottery_numbers.update(numbers) # Додаємо нові номери до множини, щоб уникнути повторень
        return sorted(list(lottery_numbers)) # Перетворюємо множину у список та сортуємо його перед поверненням

lottery_numbers = get_ticket_numbers(1, 49, 6)
print("Ваші лотерейні числа:", lottery_numbers)