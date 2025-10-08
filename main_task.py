# print('Задание 1. Обработка деления на ноль')
# first_numbers = int(input('Введите число: '))
# second_numbers = int(input('Введите число: '))
# try:
#     print(first_numbers / second_numbers)
# except ZeroDivisionError:
#     print('На ноль делить нельзя')
    
# print('Задание 2. Обработка некорректного ввода')
# first_numbers = int(input('Введите число: '))
# try:
#     second_numbers = int(input('Введите число: '))
#     print(first_numbers / second_numbers)
# except ZeroDivisionError:
#     print('На ноль делить нельзя')
# except ValueError:
#     print(f'int: {first_numbers}, нельзя делить на str')

# print('Задание 3. Создание собственных исключений')

# class EvenNumberError(Exception):
#     pass

# class NegativeNumberError(Exception):
#     pass


# def sum_list(numbers):
    
#     for n in numbers:
#         if n < 0:
#             raise NegativeNumberError('Число отрицательное!')
#         if n % 2 == 0:
#             raise EvenNumberError('Четное число!')
#     return sum(numbers)


# try:
#     num_list = [1, 1, 1, 3, 5, 7]
#     total = sum_list(num_list)
#     print(f'Сумма: {total}')
# except EvenNumberError as e:
#     print(f'Ошибка {e}')
# except NegativeNumberError as n:
#     print(f'Ошибка {n}')


# print('Задание 4. Обработка ошибок индексации')
# numbers_list = [1, 2, 3, 4]
# numbers_index = int(input('Введите индекс: '))
# try:
#     print(numbers_list[numbers_index])
# except IndexError:
#     print('В списке нет числа с таким индексом {}:'.format(numbers_index))

# print('Задание 5. Обработка ошибок преобразования типов')

# str_text = input('Введите строку, для преоброзования в float: ')
# try:
#     float_text = float(str_text)
#     print(float_text)
# except ValueError:
#     print(f'Я не могу буквы: {str_text}, сделать float(')

# print('Задание 6. Обработка ошибок импорта модулей')

# try:
#     import math
# except ImportError:
#     print("Ошибка: не удалось импортировать модуль math.")
# else:
#     try:
#         number = int(input('Введите число: '))
#         total_number = math.sqrt(number)
#         print(total_number)
#     except ValueError:
#         print(f'Найдено отрицательное число: {number}')
#     except Exception as e:
#         print(f'Произошла ошибка {e}')