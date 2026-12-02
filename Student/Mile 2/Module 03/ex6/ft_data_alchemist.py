import random


def main() -> None:
    print("=== Game Data Alchemist ===\n")

    players = [
        "Mr.Kirk", "bob", "Charlie", "stalyn", "Emma",
        "Esdrubalino", "jeff", "umar", "Miguel",
    ]
    print(f"Initial list of players: {players}")

    all_capitalized = [name.capitalize() for name in players]
    print(f"New list with all names capitalized: {all_capitalized}")

    only_capitalized = [
        name for name in players if name == name.capitalize()
    ]
    print(f"New list of capitalized names only: {only_capitalized}\n")

    scores = {name: random.randint(0, 1000) for name in all_capitalized}
    print(f"Score dict: {scores}")

    average = sum([scores[name] for name in scores]) / len(scores)
    print(f"Score average is {round(average, 2)}")

    high_scores = {
        name: scores[name] for name in scores if scores[name] > average
    }
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    main()
