#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0.0
        self._age = 0
        self.set_height(height)
        self.set_age(age)

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
            return
        self._height = height

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._age = age

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def grow(self, cm: float = 0.8) -> None:
        self.set_height(self._height + cm)

    def age(self, days: int = 1) -> None:
        self.set_age(self._age + days)

    def show(self) -> str:
        return (
            f"{self.name}: {self.get_height():.1f}cm, "
            f"{self.get_age()} days old"
        )


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self._bloomed = False

    def bloom(self) -> None:
        self._bloomed = True

    def show(self) -> str:
        if self._bloomed:
            state = f" {self.name} is blooming beautifully!"
        else:
            state = f" {self.name} has not bloomed yet"
        return f"{super().show()}\n Color: {self.color}\n{state}"


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self.get_height():.1f}cm long and "
            f"{self.trunk_diameter:.1f}cm wide."
        )

    def show(self) -> str:
        return (
            f"{super().show()}\n"
            f" Trunk diameter: {self.trunk_diameter:.1f}cm"
        )


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = 0.0

    def grow(self, cm: float = 0.8) -> None:
        super().grow(cm)
        self.nutritional_value += 0.5

    def age(self, days: int = 1) -> None:
        super().age(days)
        self.nutritional_value += 0.5

    def show(self) -> str:
        return (
            f"{super().show()}\n"
            f" Harvest season: {self.harvest_season}\n"
            f" Nutritional value: {self.nutritional_value:.0f}"
        )


def ft_plant_types() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    print(rose.show())
    print("[asking the rose to bloom]")
    rose.bloom()
    print(rose.show())

    print("\n=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    print(oak.show())
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print("\n=== Vegetable")
    tomato = Vegetable("Tomato", 5, 10, "April")
    print(tomato.show())
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.grow(2.1)
        tomato.age()
    print(tomato.show())


if __name__ == "__main__":
    ft_plant_types()
