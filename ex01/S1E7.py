from S1E9 import Character


class Baratheon(Character):
    """Representing the Baratheon family."""

    def __init__(self, first_name: str, is_alive: bool = True) -> None:
        """Build a Baratheon and set the traits of the family."""
        super().__init__(first_name, is_alive)
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "dark"

    def __str__(self) -> str:
        """Return the family traits as a readable string."""
        return f"Vector: ('{self.family_name}', '{self.eyes}', '{self.hairs}')"

    def __repr__(self) -> str:
        """Return the same string as __str__."""
        return self.__str__()


class Lannister(Character):
    """Representing the Lannister family."""

    def __init__(self, first_name: str, is_alive: bool = True) -> None:
        """Build a Lannister and set the traits of the family."""
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"

    def __str__(self) -> str:
        """Return the family traits as a readable string."""
        return f"Vector: ('{self.family_name}', '{self.eyes}', '{self.hairs}')"

    def __repr__(self) -> str:
        """Return the same string as __str__."""
        return self.__str__()

    @classmethod
    def create_lannister(cls, first_name: str,
                         is_alive: bool = True) -> "Lannister":
        """Return a new Lannister without instantiating the class first."""
        return cls(first_name, is_alive)


def main() -> None:
    """Show the behaviour of the two family classes."""
    robert = Baratheon("Robert")
    print(robert.__dict__)
    print(robert)
    cersei = Lannister("Cersei")
    print(cersei.__dict__)
    jaine = Lannister.create_lannister("Jaine", True)
    print(f"Name : {jaine.first_name, type(jaine).__name__}, "
          f"Alive : {jaine.is_alive}")


if __name__ == "__main__":
    main()
