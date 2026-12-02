def ft_water_reminder():
    n1 = int(input("Days since last watering: "))
    if n1 > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")
