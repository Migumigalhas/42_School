def ft_count_harvest_recursive():
    n = int(input("Days until harvest: "))

    def recurse(i):
        if i > n:
            print("Harvest time!")
            return
        print(f"Day {i}")
        recurse(i + 1)

    recurse(1)
