
# region = input("Введите код региона (01-10): ")
#
# if region == "01":
#     print("Город Бишкек")
# elif region == "02":
#     print("Город Ош")
# elif region == "03":
#     print("Баткенская область")
# elif region == "04":
#     print("Жалал-Абадская область")
# elif region == "05":
#     print("Нарынская область")
# elif region == "06":
#     print("Ошская область")
# elif region == "07":
#     print("Таласская область")
# elif region == "08":
#     print("Чуйская область")
# elif region == "09":
#     print("Ыссык-Кульская область")
# elif region == "10":
#     print("Иностранные номера")
# else:
#     print("Ошибка! Неверный код региона")



# домашняя работа 2
days = {
    1: 31, 2: 28, 3: 31, 4: 30,  5:  31, 6: 30,
    7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31
}


day = int(input("Введите день рождения"))
month = int(input("Введите месяц рождения"))





# условия
if (month not in days or day <1 or day > days[month]):
    print("Ошибка введите корректные даты")
else:
    if (month == 3 and day >= 21) or (month == 4 and day <= 20):
        zodiac = "Овен"
    elif (month == 4 and day >= 21) or (month == 5 and day <= 20):
        zodiac = "Телец"
    elif (month == 5 and day >= 21) or (month == 6 and day <= 21):
        zodiac = "Близнецы"
    elif (month == 6 and day >= 22) or (month == 7 and day <= 22):
        zodiac = "Рак"
    elif (month == 7 and day >= 23) or (month == 8 and day <= 23):
        zodiac = "Лев"
    elif (month == 8 and day >= 24) or (month == 9 and day <= 23):
        zodiac = "Дева"
    elif (month == 9 and day >= 24) or (month == 10 and day <= 23):
        zodiac = "Весы"
    elif (month == 10 and day >= 24) or (month == 11 and day <= 22):
        zodiac = "Скорпион"
    elif (month == 11 and day >= 23) or (month == 12 and day <= 21):
        zodiac = "Стрелец"
    elif (month == 12 and day >= 22) or (month == 1 and day <= 20):
        zodiac = "Козерог"
    elif (month == 1 and day >= 21) or (month == 2 and day <= 19):
        zodiac = "Водолей"
    elif (month == 2 and day >= 20) or (month == 3 and day <= 20):
        zodiac = "Рыбы"

print("Ваш знак ", zodiac)