class Plant:
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float) -> None:
        self.name = name
        self._height = 0.0
        self._age = 0
        self.set_height(height)
        self.set_age(age)
        self.growth_rate = growth_rate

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
        print(f"{self.name}: {round(self._height, 2)}cm, {self._age} days old")

    def grow(self) -> None:
        self.set_height(self._height + self.growth_rate)

    def updated_age(self) -> None:
        self._age += 1


def main() -> None:
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10, 0.8)
    print("Plant created: ", end="")
    rose.show()
    print("\n")
    rose.set_height(25)
    print(f"Height updated: {rose._height}cm")
    rose.set_age(30)
    print(f"Age updated: {rose._age} days")
    print("\n")
    rose.set_height(-23)
    rose.set_age(-2)
    print("\n")
    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    main()
