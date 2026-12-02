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

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")


def main() -> None:
    rose = Plants("Rose", 25, 30)
    print("=== Garden Plant Growth ===")
    rose.show()

    initial_height = rose.height

    for day in range(1, 8):
        rose.grow()
        rose.get_older()
        print(f"=== Day {day} ===")
        rose.show()

    total_growth = rose.height - initial_height
    print(f"Growth this week: {total_growth:.1f}cm")


if __name__ == "__main__":
    main()
