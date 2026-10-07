from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract base class shared by every character of the show.

    It cannot be instantiated on its own: a concrete family class must
    inherit from it and provide its own constructor.
    """

    @abstractmethod
    def __init__(self, first_name: str, is_alive: bool = True) -> None:
        """Store the given name and the life state of the character."""
        self.first_name = first_name
        self.is_alive = is_alive

    def die(self) -> None:
        """Kill the character: turn its life state from True to False."""
        self.is_alive = False


class Stark(Character):
    """A concrete character of the Stark family."""

    def __init__(self, first_name: str, is_alive: bool = True) -> None:
        """Build a Stark with a given name and an optional life state."""
        super().__init__(first_name, is_alive)


def main() -> None:
    """Show the behaviour of Character and Stark."""
    ned = Stark("Ned")
    print(ned.__dict__)
    ned.die()
    print(ned.is_alive)
    try:
        Character("hodor")
    except TypeError as error:
        print(f"TypeError: {error}")


if __name__ == "__main__":
    main()
