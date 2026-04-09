dish = str(input("Выберите «напиток», «суп», «десерт»: "))

if dish == "напиток":
    drink = input("Выберите «чай», «кофе», «сок»: ")

    match drink:
        case "чай":
            print("С вас 100 рублей")
        case "кофе":
            print("С вас 150 рублей")
        case "сок":
            print("С вас 50 рублей")
        case _:
            print("Вы не выбрали напиток")

elif dish == "суп":
    main_dish = input("Выберите «борщ», «щи», «суп-пюре»: ")

    match main_dish:
        case "борщ":
            print("С вас 200 рублей")
        case "щи":
            print("С вас 200 рублей")
        case "суп-пюре":
            print("С вас 190 рублей")
        case _:
            print("Вы не выбрали блюдо")

elif dish == "десерт":
    dessert = input("Выберите «торт», «мороженое», «фрукты»: ")

    match dessert:
        case "торт":
            print("С вас 250 рублей")
        case "мороженое":
            print("С вас 150 рублей")
        case "фрукты":
            print("С вас 160 рублей")
        case _:
            print("Вы не выбрали десерт")


else:
    print("Вы не выбрали блюдо")






