meal = input("how many meals do you want?")
your_meal = int(meal)
if your_meal < 5:
    your_price = 10

    drink = input("how many drinks do you want?")
    your_drink = int(drink)
    if your_drink < 5:
        your_price_2 = 5
        print("end of the week you spent: 105$")
    elif your_drink > 5:
        your_price_3 = 10
        print("end of the week you spent: 140$")
    else:
        print("restart to calculate again")
elif your_meal > 5:
    your_price_1 = 20
    
    drink_1 = input("how many drinks do you want?")
    your_drink_1 = int(drink_1)
    if your_drink_1 < 5:
        your_price_4 = 5
        print("end of the week you spent: 175$")
    elif your_drink_1 > 5:
        your_price_5 = 10
        print("end of the week you spent: 210$")
    else:
        print("restart to calculate again")
else:
    print("restart to calculate again")