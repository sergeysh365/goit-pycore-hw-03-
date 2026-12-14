# A function that generates a set of unique random numbers for lotteries
import random



def get_ticket_numbers(min_num: int, max_num: int, quantity: int) -> list:

    lottery_numbers = [] # Список для зберігання лотерейних номерів
    # Перевірка вхідних параметрів функції
    if not (1 <= min_num <  max_num <= 1000 and 1 <=  quantity <= (max_num - min_num + 1)):
        print("Invalid input parameters.")
        return [] # Повертаємо порожній список, якщо параметри некоректні
    else:
        numbers = random.sample(range(min_num, max_num + 1), quantity)
        lottery_numbers.extend(numbers)
        return sorted(lottery_numbers)


lottery_numbers = get_ticket_numbers(10, 20, 5)
print("Ваші лотерейні числа:", lottery_numbers)