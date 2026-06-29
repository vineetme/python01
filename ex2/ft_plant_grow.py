class Plant:
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float) -> None:
        self.name = name
        self.height = height
        self.age = age
        self.growth_rate = growth_rate

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, {self.age} days old")

    def grow(self) -> None:
        self.height += self.growth_rate

    def updated_age(self) -> None:
        self.age += 1


def main() -> None:
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25, 30, 0.8)
    rose.show()
    initial_height = rose.height
    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.grow()
        rose.show()
    growth_height = rose.height - initial_height
    print(f"Growth this week: {round(growth_height, 1)}cm")


if __name__ == "__main__":
    main()
