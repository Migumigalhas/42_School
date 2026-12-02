#!/usr/bin/env python3


class Plant:
    class _Stats:
        """Encapsulated call statistics for a Plant instance."""

        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def record_grow(self) -> None:
            self._grow_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1

        def get_grow_calls(self) -> int:
            return self._grow_calls

        def get_age_calls(self) -> int:
            return self._age_calls

        def get_show_calls(self) -> int:
            return self._show_calls

        def display(self) -> None:
            print(
                f"Stats: {self._grow_calls} grow, "
                f"{self._age_calls} age, {self._show_calls} show"
            )

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0.0
        self._age = 0
        self._stats = self._Stats()
        self.set_height(height)
        self.set_age(age)

    @staticmethod
    def is_year_old(days: int) -> bool:
        return days > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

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
        self._stats.record_grow()
        self.set_height(self._height + cm)

    def age(self, days: int = 1) -> None:
        self._stats.record_age()
        self.set_age(self._age + days)

    def show(self) -> str:
        self._stats.record_show()
        return (
            f"{self.name}: {self.get_height():.1f}cm, "
            f"{self.get_age()} days old"
        )

    def display_stats(self) -> None:
        self._stats.display()


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self._bloomed = False

    def bloom(self) -> None:
        self._bloomed = True

    def show(self) -> str:
        base_info = super().show()
        if self._bloomed:
            state = f"{self.name} is blooming beautifully!"
        else:
            state = f"{self.name} has not bloomed yet"
        return f"{base_info}\nColor: {self.color}\n{state}"


class Seed(Flower):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str,
        seeds: int = 0,
    ) -> None:
        super().__init__(name, height, age, color)
        self._seeds = max(0, seeds)

    def bloom(self, seeds: int = 42) -> None:
        super().bloom()
        self._seeds = max(0, seeds)

    def get_seeds(self) -> int:
        return self._seeds if self._bloomed else 0

    def show(self) -> str:
        return f"{super().show()}\nSeeds: {self.get_seeds()}"


class Tree(Plant):
    class _TreeStats(Plant._Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade_calls = 0

        def record_shade(self) -> None:
            self._shade_calls += 1

        def get_shade_calls(self) -> int:
            return self._shade_calls

        def display(self) -> None:
            super().display()
            print(f"{self._shade_calls} shade")

    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self._stats: Tree._TreeStats = self._TreeStats()

    def produce_shade(self) -> None:
        self._stats.record_shade()
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self.get_height():.1f}cm long and "
            f"{self.trunk_diameter:.1f}cm wide."
        )

    def show(self) -> str:
        return (
            f"{super().show()}\n"
            f"Trunk diameter: {self.trunk_diameter:.1f}cm"
        )


def show_plant_statistics(plant: Plant) -> None:
    """Standalone function displaying statistics for any plant."""
    print(f"[statistics for {plant.name}]")
    plant.display_stats()


def ft_garden_analytics() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    for days in (30, 400):
        print(f"Is {days} days more than a year? -> {Plant.is_year_old(days)}")

    print("\n=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    print(rose.show())
    show_plant_statistics(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow(8.0)
    rose.bloom()
    print(rose.show())
    show_plant_statistics(rose)

    print("\n=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    print(oak.show())
    show_plant_statistics(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    show_plant_statistics(oak)

    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80, 45, "yellow")
    print(sunflower.show())
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30.0)
    sunflower.age(20)
    sunflower.bloom(42)
    print(sunflower.show())
    show_plant_statistics(sunflower)

    print("\n=== Anonymous")
    anon = Plant.create_anonymous()
    print(anon.show())
    show_plant_statistics(anon)


if __name__ == "__main__":
    ft_garden_analytics()
