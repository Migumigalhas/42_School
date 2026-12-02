import random

ACHIEVEMENTS = [
    "Crafting Genius",
    "Strategist",
    "World Savior",
    "Speed Runner",
    "Survivor",
    "Master Explorer",
    "Treasure Hunter",
    "Unstoppable",
    "First Steps",
    "Collector Supreme",
    "Untouchable",
    "Sharp Mind",
    "Boss Slayer",
    "Hidden Path Finder",
]


def gen_player_achievements() -> set[str]:
    count = random.randint(5, 9)
    return set(random.sample(ACHIEVEMENTS, count))


def main() -> None:
    print("=== Achievement Tracker System ===\n")

    players = [
        ("Alice", gen_player_achievements()),
        ("Bob", gen_player_achievements()),
        ("Charlie", gen_player_achievements()),
        ("Dylan", gen_player_achievements()),
    ]

    distinct: set[str] = set()
    common = set(ACHIEVEMENTS)
    for name, achievements in players:
        print(f"Player {name}: {achievements}")
        distinct = distinct.union(achievements)
        common = common.intersection(achievements)

    print(f"\nAll distinct achievements: {distinct}")
    print(f"\nCommon achievements: {common}\n")

    rare: set[str] = set()
    for name, achievements in players:
        others: set[str] = set()
        for other_name, other_achievements in players:
            if other_name != name:
                others = others.union(other_achievements)
        unique = achievements.difference(others)
        rare = rare.union(unique)
        print(f"Only {name} has: {unique}")

    print()

    for name, achievements in players:
        missing = set(ACHIEVEMENTS).difference(achievements)
        print(f"{name} is missing: {missing}")


if __name__ == "__main__":
    main()
