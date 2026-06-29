class Plant:
    class Stats:
        def __init__(self) -> None:
            self._grow_calls: int = 0
            self._age_calls: int = 0
            self._show_calls: int = 0

        def grow_called(self) -> None:
            self._grow_calls += 1

        def age_called(self) -> None:
            self._age_calls += 1

        def show_called(self) -> None:
            self._show_calls += 1

        def display(self) -> None:
            print(
                    f"Stats: {self._grow_calls} grow, "
                    f"{self._age_calls} age, {self._show_calls} show"
            )

    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float) -> None:
        self.name = name
        self._height = 0.0
        self._age = 0
        self.set_height(height)
        self.set_age(age)
        self.growth_rate = growth_rate
        self.stats = Plant.Stats()

    @staticmethod
    def is_older_than_year(days: int) -> bool:
        return days > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0, 0.0)

    def set_height(self, new_height: float) -> None:
        if (new_height < 0):
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = new_height

    def get_height(self) -> float:
        return self._height

    def set_age(self, new_age: int) -> None:
        if (new_age < 0):
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = new_age

    def get_age(self) -> int:
        return self._age

    def show(self) -> None:
        self.stats.show_called()
        print(f"{self.name}: {round(self._height, 2)}cm, {self._age} days old")

    def show_stats(self) -> None:
        print(f"[statistics for {self.name}]")
        self.stats.display()

    def grow(self) -> None:
        self.stats.grow_called()
        self.set_height(self._height + self.growth_rate)

    def updated_age(self) -> None:
        self.stats.age_called()
        self._age += 1


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float, color: str) -> None:
        super().__init__(name, height, age, growth_rate)
        self.color = color
        self.bloomed = False

    def bloom(self) -> None:
        print(f"[asking the {self.name} to grow and bloom]")
        self.grow()
        self.bloomed = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")

        if self.bloomed:
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float, color: str) -> None:
        super().__init__(name, height, age, growth_rate, color)
        self.seed_count = 0

    def bloom(self) -> None:
        super().bloom()
        self.seed_count = 42

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.seed_count}")


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float, trunk_diameter: float) -> None:
        super().__init__(name, height, age, growth_rate)
        self.trunk_diameter = trunk_diameter
        self._shade_calls = 0

    def produce_shade(self) -> None:
        self._shade_calls += 1
        print(f"[asking the {self.name} to produce shade")
        print(f"Tree {self.name} now produces a shade of ", end="")
        print(f"{self._height}cm long and {self.trunk_diameter}cm wide")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")

    def show_stats(self) -> None:
        super().show_stats()
        print(f" {self._shade_calls} shade")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float, harvest_season: str) -> None:
        super().__init__(name, height, age, growth_rate)
        self.harvest_season = harvest_season
        self.nutritional_value = 0

    def grow(self) -> None:
        super().grow()
        self.nutritional_value += 1

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")


def display_any_plant_stats(plant: Plant) -> None:
    plant.show_stats()


def main() -> None:
    print("=== Garden Statistics ===")

    print("=== Check year-old ===")
    print("Is 30 days more than a year? ->", Plant.is_older_than_year(30))
    print("Is 400 days more than a year? ->", Plant.is_older_than_year(400))

    print("\n=== Flower ===")
    rose = Flower("Rose", 15.0, 10, 8, "Red")
    rose.show()
    rose.show_stats()

    rose.bloom()
    rose.show()
    rose.show_stats()

    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 1, 5.0)
    oak.show()
    oak.show_stats()

    oak.produce_shade()
    oak.show_stats()

    print("\n=== Seed ===")
    sunflower = Seed("Sunflower", 80.0, 45, 1.5, "yellow")
    for _ in range(20):
        sunflower.grow()
    sunflower.show()
    sunflower.show_stats()

    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.updated_age()
    sunflower.bloom()
    sunflower.show()
    sunflower.show_stats()

    print("\n=== Anonymous ===")
    unknown = Plant.anonymous()
    unknown.show()
    display_any_plant_stats(unknown)


if __name__ == "__main__":
    main()
