#!/usr/bin/env python3

class Plants:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def grow(self, cm: float = 0.8) -> None:
        self.height += cm

    def get_older(self, days: int = 1) -> None:
        self.age += days

    def show(self) -> str:
        return (f"{self.name}: {self.height:.1f}cm, {self.age} days old")


def ft_plants() -> None:
    plant_data = [
        ("Rose", 25, 30),
        ("Sunflower", 60, 40),
        ("Tulip", 55, 30),
        ("Violet", 40, 60),
    ]

    plants = [Plants(*data) for data in plant_data]

    print("=== Plant Factory Output ===")
    for plant in plants:
        print(f"Created: {plant.show()}")


if __name__ == "__main__":
    ft_plants()
